# Foundations: color, type, shape, motion, layout

Sources: `styles/*` and `foundations/*` on m3.material.io. Contents: [Color](#color) / [Typography](#typography) / [Shape](#shape) / [Motion](#motion) / [States and elevation](#states-and-elevation) / [Spacing](#spacing) / [Layout](#layout) / [Icons](#icons)

## Color

### Choosing a role

| Role | Use |
|---|---|
| `primary` / `onPrimary` | Most important actions, active states |
| `primaryContainer` / `onPrimaryContainer` | Fill for elements that should stand out, such as a FAB |
| `secondary` family | Less urgent elements, selected navigation items, tonal buttons, filter chips |
| `tertiary` family | Small accents: badges, input fields, contrast with primary |
| `error` family | Errors. Stays the same with dynamic color |
| `surface` / `onSurface` / `onSurfaceVariant` | Background and the text on it (standard / lower emphasis) |
| `surfaceContainerLowest` to `Highest` | Five container levels. `surfaceContainer` is the default; use the others for nesting and hierarchy on large screens |
| `inverseSurface` / `inverseOnSurface` / `inversePrimary` | Elements that reverse their surroundings, such as snackbars |
| `outline` | Meaningful boundaries, such as a text field border (needs 3:1) |
| `outlineVariant` | Decoration, such as dividers and card outlines |

- Contrast isn't guaranteed outside matching pairs. `*Container` roles are fills only, never text or icon colors.
- Typically the body area is `surface` and the navigation area is `surfaceContainer`. Keep that mapping at every breakpoint.
- `*Fixed`, `surfaceBright`, and `surfaceDim` are add-on roles. Skip them unless you can say why they're needed. `*Fixed` doesn't change between light and dark, so it easily causes contrast problems.
- Don't tint surfaces by elevation as in M2. Pick a surface container instead.

### Choosing a scheme

- **Dynamic** (from wallpaper or content): a good default for personal apps. It follows the user's contrast setting, and colors differ per device.
- **Static** (baseline or generated from a brand color): enterprise apps, iOS, or partway through an M2 migration.
- With dynamic color, still provide a static fallback for devices without it (Android 11 and lower).
- Generate custom schemes from a source color with Material Theme Builder or `material-color-utilities`. Hand-picking each role breaks contrast.

## Typography

15 baseline styles and 15 emphasized ones. Size and line height match; emphasized styles are heavier.

| Style | Size / line height / tracking | Weight | Emphasized |
|---|---|---|---|
| displayLarge | 57 / 64 / -0.25 | 400 | 500 |
| displayMedium | 45 / 52 / 0 | 400 | 500 |
| displaySmall | 36 / 44 / 0 | 400 | 500 |
| headlineLarge | 32 / 40 / 0 | 400 | 500 |
| headlineMedium | 28 / 36 / 0 | 400 | 500 |
| headlineSmall | 24 / 32 / 0 | 400 | 500 |
| titleLarge | 22 / 28 / 0 | 400 | 500 |
| titleMedium | 16 / 24 / 0.15 | 500 | 700 |
| titleSmall | 14 / 20 / 0.1 | 500 | 700 |
| bodyLarge | 16 / 24 / 0.5 | 400 | 500 |
| bodyMedium | 14 / 20 / 0.25 | 400 | 500 |
| bodySmall | 12 / 16 / 0.4 | 400 | 500 |
| labelLarge | 14 / 20 / 0.1 | 500 | 700 |
| labelMedium | 12 / 16 / 0.5 | 500 | 700 |
| labelSmall | 11 / 16 / 0.5 | 500 | 700 |

- Display is for short text or numbers, headline for headings on small screens, title for medium emphasis, body for running text, and label for text inside components.
- Use emphasized styles for selected or unread items, key actions, and headings. Components use baseline styles by default, so swap them deliberately. Emphasizing everything emphasizes nothing.
- To change typefaces, replace brand (large text) and plain (small text). Keep the sizes and adjust line height and tracking.
- Japanese is in the medium language-height category (about 7% more line height). Fixed-height components assume Latin text, so check real renderings for cramped or clipped text.
- Aim for 40-60 characters per line (up to 120 on large screens).

## Shape

| Token | Corner | Token | Corner |
|---|---|---|---|
| none | 0dp | large-increased | 20dp |
| extra-small | 4dp | extra-large | 28dp |
| small | 8dp | extra-large-increased | 32dp |
| medium | 12dp | extra-extra-large | 48dp |
| large | 16dp | full | Fully rounded |

- Nesting: inner radius = outer radius - padding. Equal values look uneven.
- On information-dense containers such as cards, large cut corners or full rounding clip the content.
- Contrast between round and square corners draws attention. Without a reason, it is noise.
- Use the shape library (35 shapes) for image crops, avatars, decoration, and progress, not for text-heavy containers. Don't give a shape a fixed meaning.
- Use shape morphing to communicate a state change: pressed, selected, in progress.

## Motion

Motion is physics-based and uses springs. Use one scheme per product: `expressive` overshoots and settles, `standard` is restrained and utilitarian.

| Type | Applies to |
|---|---|
| spatial | Position, size, rotation, corner radius |
| effects | Color, opacity (never overshoots) |

| Speed | Applies to |
|---|---|
| fast | Small components, such as switches and buttons |
| default | Partial-screen motion, such as a bottom sheet or an expanding navigation rail |
| slow | Full-screen transitions |

Damping / stiffness:

| Token | expressive | standard |
|---|---|---|
| fast spatial | 0.6 / 800 | 0.9 / 1400 |
| default spatial | 0.8 / 380 | 0.9 / 700 |
| slow spatial | 0.8 / 200 | 0.9 / 300 |
| fast effects | 1 / 3800 | same |
| default effects | 1 / 1600 | same |
| slow effects | 1 / 800 | same |

Easing and duration tokens are the legacy system, but screen transition patterns still use them. `assets/m3-tokens.css` has approximate curves for the web.

Choosing a screen transition:

| Relationship | Pattern |
|---|---|
| An element expands, such as a card into its details | Container transform |
| Moving down or up the hierarchy | Forward and backward |
| Peers at the same level, such as tabs | Lateral |
| Switching navigation destinations | Top level (a quick fade; don't imply a relationship by sliding) |
| Dialogs, menus, sheets | Enter and exit |

## States and elevation

State layer opacity: hover 8%, focus 10%, pressed 10%, dragged 16%. The layer uses the content (on) color, and only one applies at a time.

Elevation: levels 0-5 = 0 / 1 / 3 / 6 / 8 / 12dp. Resting elements go no higher than level 3. Separate elements with surface color first; use shadows only over busy backgrounds or to encourage interaction. Don't change components' default elevation.

## Spacing

A linear scale where `space100` is 8dp: 2 (25), 4 (50), 6 (75), 8 (100), 10 (125), 12 (150), 14 (175), 16 (200), 20 (250), 24 (300), 32 (400), 36 (450), 40 (500), 48 (600), 56 (700), 64 (800), 72 (900). Name custom values by the same rule (18dp = space225).

- Lay out with padding and gaps on the parent instead of adding margins to each child.
- Keep spacing unchanged when text is scaled to 200%.
- Offer higher density as a user setting, and don't let targets fall below 48x48 by default.

## Layout

| Breakpoint | Width | Panes (recommended) | Navigation | Window margin |
|---|---|---|---|---|
| Compact | Under 600dp | 1 | Navigation bar | 16dp |
| Medium | 600-839dp | 1 (2 if low density) | 1 pane: rail / 2 panes: bar | 24dp |
| Expanded | 840-1199dp | 2 | Rail (collapsed / expanded) | 24dp |
| Large | 1200-1599dp | 2 | Rail | 24dp |
| Extra-large | 1600dp and up | 2-3 | Expanded rail works well | 24dp |

- Panes are 24dp apart. Fixed panes are 360dp wide at expanded and 412dp at large and up. Keep at least one pane flexible.
- Branch on window width, not device type. It changes at runtime with folding, rotation, and split screen.
- Canonical layouts: list-detail, supporting pane, feed.
- To adapt to larger windows, ask in order: what to reveal, how to divide it, what to resize, what to reposition, what to swap.
- Don't swap components with different functions, such as a button for a menu. A compact bottom sheet → a menu at medium, or a full-screen dialog → a basic dialog, is fine.
- At medium, keep key actions out of the top 25% of the screen, which is hard to reach.
- A scaffold has three layers: bars at the edges, rails inside them (toolbars, FAB, navigation rail), and panes in the center.

## Icons

Use Material Symbols. The standard size is 24dp; 20, 40, and 48dp are also supported. Show selection with fill, or with a heavier weight if there is no filled version.
