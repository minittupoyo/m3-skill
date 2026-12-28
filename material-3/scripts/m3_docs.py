#!/usr/bin/env python3
"""Read m3.material.io (a JavaScript-only site) as Markdown, including token tables.

  m3_docs.py list [FILTER]
  m3_docs.py get SLUG [--section NAME] [--tokens] [--grep REGEX]
  m3_docs.py search REGEX [--in SLUG_FILTER]

SLUG may be a full URL. Standard library only.
"""
import argparse
import hashlib
import json
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path

BASE = "https://m3.material.io/"
CACHE = Path(tempfile.gettempdir()) / "m3-docs-cache"
TTL = 24 * 3600


def fetch(path):
    cached = CACHE / hashlib.sha256(path.encode()).hexdigest()
    if cached.exists() and time.time() - cached.stat().st_mtime < TTL:
        return cached.read_text(encoding="utf-8")
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "m3-docs-reader"})
    with urllib.request.urlopen(req, timeout=30) as res:
        text = res.read().decode("utf-8")
    CACHE.mkdir(parents=True, exist_ok=True)
    tmp = cached.with_suffix(f".{time.time_ns()}")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(cached)
    return text


def page_index():
    main = re.search(r'src="/?(static/angular/main\.[0-9a-f]+\.js)"', fetch(""))
    if not main:
        sys.exit("Site layout changed: main bundle not found. Open m3.material.io in a browser instead.")
    pairs = re.findall(r'\{"slug":"([^"]*)","exportedCarbonFileId":"([^"]+)"', fetch(main[1]))
    if not pairs:
        sys.exit("Site layout changed: page index not found. Open m3.material.io in a browser instead.")
    return dict(pairs)


class ToMarkdown(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out, self.href, self.cell = [], None, 0

    def handle_starttag(self, tag, attrs):
        if re.fullmatch(r"h[1-6]", tag):
            self.out.append("\n\n" + "#" * (int(tag[1]) + 1) + " ")
        elif tag == "li":
            self.out.append(" - " if self.cell else "\n- ")
        elif tag in ("td", "th"):
            self.cell += 1
            self.out.append(" | ")
        elif tag in ("p", "br", "tr", "div", "pre"):
            self.out.append(" " if self.cell else "\n")
        elif tag == "a":
            self.href = dict(attrs).get("href")

    def handle_endtag(self, tag):
        if tag == "a" and self.href:
            self.out.append(f" ({self.href})")
            self.href = None
        elif tag in ("td", "th"):
            self.cell -= 1

    def handle_data(self, data):
        self.out.append(re.sub(r"\s+", " ", data) if self.cell else data)


def to_md(html):
    parser = ToMarkdown()
    parser.feed(html or "")
    text = "".join(parser.out).replace("\xa0", " ")
    text = re.sub(r"\n- \s*\n+", "\n- ", text)
    return re.sub(r"\n\s*\n+", "\n\n", text).strip()


def fmt(value):
    value = {k: v for k, v in value.items() if k not in ("name", "state") and not k.startswith(("revision", "create"))}
    if len(value) != 1:
        return json.dumps(value)
    kind, v = next(iter(value.items()))
    if kind == "color":
        rgb = [round(v.get(c, 0) * 255) for c in ("red", "green", "blue")]
        alpha = v.get("alpha", 1)
        return "#%02X%02X%02X" % tuple(rgb) + ("" if alpha == 1 else f" alpha {alpha:g}")
    if isinstance(v, dict) and "unit" in v:
        return length(v)
    if kind == "undefined":
        return "undefined"
    if kind == "shape":
        return fmt_shape(v)
    if kind == "type":
        return fmt_type(v)
    if isinstance(v, dict):
        return json.dumps(v)
    return f"{v:g}" if isinstance(v, float) else str(v)


def length(v):
    unit = v.get("unit", "").lower().replace("dips", "dp").replace("points", "pt").replace("percent", "%")
    return f"{v.get('value', 0):g}{unit}"


def fmt_shape(v):
    if v.get("family") == "SHAPE_FAMILY_CIRCULAR":
        return "full"
    corners = ("topLeft", "topRight", "bottomRight", "bottomLeft")
    default = v.get("defaultSize", {"unit": "DIPS"})
    sizes = [length(v.get(c, default)) for c in corners]
    return sizes[0] if len(set(sizes)) == 1 else " ".join(f"{c}={s}" for c, s in zip(corners, sizes))


def fmt_type(v):
    parts = ["/".join(v.get("fontNames", {}).get("values", [])), f"w{v.get('fontWeight', '?')}"]
    parts += [f"{k}={length(v[f])}" for k, f in (("size", "fontSize"), ("line", "lineHeight"), ("tracking", "fontTracking")) if f in v]
    return " ".join(parts)


def token_rows(kind, resource):
    ref = resource.split("components/")[1] if "components/" in resource else resource.split("/")[1]
    system = json.loads(fetch(f"_dsm/data/dsdb-m3/latest/{kind}.{ref}.json"))["system"]
    tags = {t["name"]: t["tagName"] for t in system.get("tags", [])}
    direct = {}
    for v in system.get("values", []):
        direct.setdefault(v["name"].split("/values/")[0], v.get("tokenName"))
    rows = []
    for token in system.get("tokens", []):
        seen = {}
        for tree in system["contextualReferenceTrees"].get(token["name"], {}).get("contextualReferenceTree", []):
            context = "+".join(tags.get(t, t) for t in tree.get("contextTags", []))
            value = fmt(tree.get("resolvedValue", {}))
            if value not in ("undefined", "{}"):
                seen.setdefault(value, context)
        # Google-internal (1p) and iOS values only matter when nothing else is defined.
        public = {v: c for v, c in seen.items() if not re.search(r"\bios|\b1p", c)}
        seen = public or seen
        ref_name = direct.get(token["name"])
        values = "; ".join(f"{v} [{c}]" if c else v for v, c in seen.items())
        rows.append(f"{token['tokenName']} = " + (f"{ref_name} -> " if ref_name else "") + values)
    return sorted(set(rows))


def status_rows(resource):
    data = json.loads(fetch(f"_dsm/data/dsdb-m3/latest/STATUS_TABLE.{resource.split('components/')[1]}.json"))
    rows = sorted(data.get("connections", []), key=lambda c: c.get("orderInComponent", 0))
    return [f"[status] {c.get('displayName')}: {c.get('status')} {c.get('resourceUrl', '')}" for c in rows]


def render(slug, file_id, section=None, tokens=False):
    page = json.loads(fetch(f"_dsm/content/m3/latest/{file_id}"))
    lines = [f"# {page.get('headerTitle') or page['title']}", f"Source: {BASE}{slug}"]
    sections = [s for s in page["sections"] if s.get("isVisible", True)]
    if section:
        key = re.sub(r"[^a-z0-9]", "", section.lower())
        wanted = [s for s in sections if key in re.sub(r"[^a-z0-9]", "", s["name"].lower())]
        if not wanted:
            sys.exit("No such section. Available: " + ", ".join(s["name"] for s in sections))
        sections = wanted
    seen_tables = set()
    for s in sections:
        lines.append(f"\n## [{s['name']}]")
        for block in s["contentBlocks"]:
            if block.get("isHidden"):
                continue
            for c in block["contentChunks"]:
                if c.get("htmlValue"):
                    lines.append(to_md(c["htmlValue"]))
                if c.get("snippetCode"):
                    lines.append(f"```{c.get('snippetLanguage') or ''}\n{c['snippetCode']}\n```")
                caption = to_md(c.get("footer"))
                if caption or c.get("altText"):
                    mark = f"{c['captionModifier']}: " if c.get("captionModifier") else ""
                    lines.append(f"[figure] {mark}{caption or c['altText']}")
                kind = c.get("libraryModuleType")
                if kind == "STATUS_TABLE":
                    lines += status_rows(c["resourceName"])
                elif kind and (kind, c["resourceName"]) not in seen_tables:
                    seen_tables.add((kind, c["resourceName"]))
                    if tokens:
                        lines += token_rows(kind, c["resourceName"])
                    else:
                        lines.append(f"[{kind}: rerun with --tokens]")
    return "\n".join(lines)


def resolve(slug, index):
    slug = re.sub(r"^https?://m3\.material\.io/?", "", slug).split("#")[0].strip("/")
    if slug in index:
        return slug, None
    parent, _, tab = slug.rpartition("/")
    if parent in index:
        return parent, tab
    close = [s for s in index if slug.split("/")[-1] in s]
    sys.exit(f"Unknown page: {slug}\n" + "\n".join(close or ["Run `list` to see every page."]))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("list")
    p.add_argument("filter", nargs="?", default="")
    p = sub.add_parser("get")
    p.add_argument("slug")
    p.add_argument("--section")
    p.add_argument("--tokens", action="store_true")
    p.add_argument("--grep", help="only print lines matching this regex")
    p = sub.add_parser("search")
    p.add_argument("regex")
    p.add_argument("--in", dest="within", default="")
    args = parser.parse_args()

    index = page_index()
    if args.cmd == "list":
        print("\n".join(sorted(s for s in index if args.filter in s)))
    elif args.cmd == "get":
        slug, tab = resolve(args.slug, index)
        text = render(slug, index[slug], args.section or tab, args.tokens)
        if args.grep:
            text = "\n".join(l for l in text.splitlines() if re.search(args.grep, l, re.I))
        print(text)
    else:
        pages = [(s, i) for s, i in index.items() if args.within in s]
        with ThreadPoolExecutor(8) as pool:
            texts = pool.map(lambda p: render(*p), pages)
            for (slug, _), text in zip(pages, texts):
                for line in text.splitlines():
                    if re.search(args.regex, line, re.I):
                        print(f"{slug}: {line[:300]}")


if __name__ == "__main__":
    try:
        main()
    except urllib.error.URLError as e:
        sys.exit(f"Fetch failed: {e}. Open m3.material.io in a browser instead.")
