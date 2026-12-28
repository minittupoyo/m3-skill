---
name: material-3
description: Design, build, review, and migrate Material Design 3 (M3) and Material 3 Expressive UI using Google's primary sources. Use whenever the conversation involves Material 3, Material You, M3 Expressive, MaterialTheme, MaterialExpressiveTheme, dynamic color, color roles, motion schemes, shape morphing, ButtonGroup, SplitButton, FAB menu, floating toolbars, LoadingIndicator, wavy progress, or WideNavigationRail, and whenever creating, changing, or reviewing UI built with Jetpack Compose Material3, MDC-Android, Material Web, or Flutter Material widgets, even if the user never says "Material 3". Also covers theming, component choice, design review, and M2 to M3 or M3 to Expressive migration.
---

# Material 3 / Material 3 Expressive

Expressive is an extension of M3, not a new version (there is no M4). It adds spring motion, shape morphing, emphasized typography, and new components on top of the same M3 foundations: color roles, type scale, shape, and layout.

This skill reflects December 2026. M3 changes quickly, so remembered knowledge is often stale. Where memory and this skill disagree, trust the skill. When exact values or APIs matter, check the primary source as described next.

## Looking things up

m3.material.io is rendered with JavaScript, so a normal web fetch returns no content. Use the bundled script (Python 3, standard library only).

```bash
python scripts/m3_docs.py list components/                         # list pages
python scripts/m3_docs.py get components/split-button/guidelines   # URLs work too; the last part is the tab name
python scripts/m3_docs.py get components/buttons/specs --tokens --grep 'button\.medium\.'
python scripts/m3_docs.py search 'no longer recommended' --in components/
```

- `--tokens` can print hundreds of lines for one component, so narrow it with `--grep`.
- `[status]` lines in the `overview` tab show availability per platform.
- `[3p+compose+light]` after a value is the context it applies to.

Use Google sources only: m3.material.io, developer.android.com, Google Maven (dl.google.com), the androidx / material-components / flutter organizations on github.com, and design.google. Blogs and Q&A sites often describe retired specs or APIs that don't exist.

## Workflow

1. **Check the platform and version.** This decides what is available. Look at `build.gradle.kts`, the version catalog, `package.json`, or `pubspec.yaml`.

   | Platform | M3 | Expressive |
   |---|---|---|
   | Jetpack Compose | Stable | Mostly stable from `material3:1.5.0`. The only platform getting new features |
   | Android Views (MDC) | Stable | Supported in 1.14.0, the final stable feature release. Maintenance only from here |
   | Web (`@material/web`) | Available | Not implemented. The library is in maintenance mode |
   | Flutter | Available | Not supported |

   If the user wants Expressive where it isn't supported, say there is no official implementation, then offer to recreate it with tokens. Don't write as if official components exist.

2. **Decide how far to go with Expressive.** When editing an existing app, follow its conventions and don't make it Expressive unasked. For new UI or a redesign, default to the Expressive components; use the `standard` motion scheme for utilitarian products.

3. **Pick one main goal per screen and distribute emphasis.** The key action gets the largest size and the strongest color. See `references/expressive.md`.

4. **Choose components.** Check the replacement table below, then `references/components.md` for usage and constraints.

5. **Implement.** Take color, type, shape, and motion from tokens.

6. **Verify with the checklist below.** For Compose, build whenever possible.

## Reference files

Read only what the task needs.

| File | Read it for |
|---|---|
| `references/foundations.md` | Color roles, type scale, shape, motion, elevation, spacing, breakpoints, panes |
| `references/components.md` | Choosing components, dimensions, what not to do |
| `references/expressive.md` | Designing Expressive screens, making existing screens Expressive, design review |
| `references/compose.md` | Writing or fixing Compose code (compiled examples and pitfalls) |
| `references/other-platforms.md` | Android Views, Web, Flutter |
| `assets/m3-tokens.css` | M3 tokens for the web. Copy it and swap in your color scheme |

## Deprecated patterns and replacements

These slip in easily when copying older examples. Use the right-hand column for new UI. Existing usages still work, so point them out rather than replacing them unasked.

| Deprecated | Replacement |
|---|---|
| Segmented button | Connected button group |
| Navigation drawer | Expanded navigation rail |
| Navigation bar (80dp) | Flexible navigation bar (64dp) |
| Navigation rail (80dp) | Collapsed / expanded navigation rail |
| Bottom app bar | Docked toolbar |
| Medium / large app bar | Medium flexible / large flexible app bar |
| Small FAB, surface-colored FAB | FAB (56dp) in a tonal or primary color style |
| Baseline extended FAB | Small extended FAB |
| Speed dial, stacked small FABs | FAB menu |
| Indeterminate circular progress under 5 seconds | Loading indicator |
| Assist chip, suggestion chip | XS button |
| 24dp side padding on small buttons | 16dp |
| `androidx.compose.material` (M2) | `androidx.compose.material3` |

Terms changed too: window size class → breakpoint, top app bar → app bar. Compose type names keep the old terms.

## Checklist

- Colors come from color roles and only in matching pairs, such as `onPrimary` on `primary`. No hard-coded hex or "close enough" colors.
- `outline` marks the boundaries of interactive elements; `outlineVariant` is for decoration and dividers.
- The UI works in both light and dark themes.
- Text uses the type scale and corners use the shape scale. For nested corners, inner radius = outer radius - padding.
- Position, size, and shape changes use spatial springs; color and opacity changes use effects springs.
- Touch targets are at least 48x48dp, including for 32dp and 40dp buttons.
- Selection isn't shown by color alone: shape, icon fill, or text weight changes too.
- Icon-only buttons have an accessible label.
- Navigation and pane count change across compact, medium, and expanded, rather than the layout just stretching.
- There is one FAB per screen, and a navigation bar and toolbar never appear together.
- Expressive touches support the main goal. The whole product has only 1-2 hero moments.
