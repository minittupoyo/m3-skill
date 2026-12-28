# Choosing components and their constraints

Source: `components/*` on m3.material.io. For details not covered here, run `python scripts/m3_docs.py get components/<name>/guidelines`.

Contents: [Which component](#which-component) / [Buttons](#buttons) / [FAB](#fab) / [Navigation and bars](#navigation-and-bars) / [Input and selection](#input-and-selection) / [Content and containers](#content-and-containers) / [Progress](#progress) / [Notifications and interruptions](#notifications-and-interruptions)

## Which component

| Goal | Use |
|---|---|
| Keep the screen's most important positive action visible | FAB, or extended FAB if it needs a label |
| Open 2-6 related actions from a FAB | FAB menu |
| Attach related actions to a main action | Split button |
| Switch between close options or views (2-5) | Connected button group |
| Make adjacent actions react to each other | Standard button group |
| Filter by one or more criteria | Filter chip |
| Actions for the current page | Floating toolbar |
| Actions shared across pages | Docked toolbar |
| Temporary list of actions | Menu |
| 3-5 main destinations (compact) | Flexible navigation bar |
| 3-7 main destinations (medium and up) | Navigation rail |
| Group content at the same level | Tabs, also when there are two or fewer destinations |
| Turn a setting on or off | Switch (takes effect immediately) |
| Select several / select one | Checkbox / radio button |
| Pick a number quickly | Scroll field |
| Wait under 200ms | Nothing |
| Wait 200ms-5s | Loading indicator |
| Wait over 5s, or progress is known | Progress indicator |
| Brief confirmation, undo | Snackbar |
| Interruption that needs a decision | Dialog |
| Supplementary content | Bottom sheet (compact / medium), side sheet (expanded and up) |

## Buttons

Buttons, icon buttons, split buttons, and button groups share the same heights.

| Size | Height | Square corner | Pressed corner | Icon (button) | Side padding (button) |
|---|---|---|---|---|---|
| XS | 32dp | 12dp | 8dp | 20dp | 12dp |
| S (default) | 40dp | 12dp | 8dp | 20dp | 16dp |
| M | 56dp | 16dp | 12dp | 24dp | 24dp |
| L | 96dp | 28dp | 16dp | 32dp | 48dp |
| XL | 136dp | 28dp | 16dp | 40dp | 64dp |

- Emphasis order: filled > tonal > elevated / outlined > text. Limit the strongest style to one per screen.
- L and XL are for hero moments and key actions. Making every button large removes the hierarchy.
- Labels are 1-3 words, sentence case, and never wrap.
- Toggling switches the shape between round and square. Keep label length similar in both states.
- Icon buttons come in narrow, default, and wide. For toggles, use an outlined icon when unselected and a filled one when selected. Don't use a toggle for actions without a selected state, such as opening a menu.

**Button group**
- Standard: pressing a button changes its neighbors' width. Use the same size and shape throughout and vary color and width. Width follows the content.
- Connected: for selection. Use toggle buttons only, in a single color style, with 2dp gaps. Fill the container's width, with a maximum width on large screens.
- Keep it on one row without wrapping. Put what doesn't fit in a trailing overflow menu.
- The container itself isn't focusable and has no label.

**Split button**
- The leading button has 1-2 words and an icon. The trailing button always has the expand icon, which rotates 180 degrees when open.
- Have the trailing button announce its expanded state and which additional actions it opens.
- Place the menu 4dp away, aligned with the trailing button.

## FAB

| | FAB | Medium | Large |
|---|---|---|---|
| Height | 56dp | 80dp | 96dp |
| Corner | 16dp | 20dp | 28dp |
| Icon | 24dp | 28dp | 36dp |

Small, medium, and large extended FABs use the same heights.

- One per screen, never on individual components such as cards. Not every screen needs one.
- Use it for positive actions such as create or share, not for destructive or ambiguous ones. Hide it when unavailable instead of disabling it.
- An extended FAB always has a label of 1-2 words that doesn't wrap.

**FAB menu**
- Opens where the FAB is, on the trailing side of the screen. Don't open it from an extended FAB or any other component.
- 2-6 closely related items. Labels are required, and keep the icons.
- Match the original FAB's color family (primary / secondary / tertiary).
- Don't combine it with a toolbar or navigation rail (a plain FAB is fine).

## Navigation and bars

**Navigation bar (flexible)**: 64dp high. Items are vertical at compact and horizontal at medium. 3-5 items, labels required. Items stay fixed: no scrolling, and no truncated, shrunken, or wrapped labels.

**Navigation rail**: collapsed 96dp (narrow 80dp), expanded 220-360dp. 3-7 items plus an optional FAB above them. Keep it in the same place on every screen. The expanded rail, including its modal form, takes over from the navigation drawer.

**App bar**: describes the current page and holds 1-2 actions. Put any others in a toolbar.

| Variant | Height | With subtitle | Title |
|---|---|---|---|
| Small | 64dp | Same | titleLarge |
| Medium flexible | 112dp | 136dp | headlineMedium |
| Large flexible | 120dp | 152dp | displaySmall |

Use a flexible variant for long titles, with two lines at most. Don't wrap in the small variant. Don't round the corners. On scroll, separate it from the content with color, not a shadow. Use at most one button with a fill.

**Toolbar**: 64dp high.
- Docked: full width at the bottom of the window, with square corners (large web screens are an exception).
- Floating: fully rounded. Keep it at least 16dp from the window edge, or 24dp when vertical. Put extra actions in an overflow menu. Square icon buttons clash with its shape, so don't use them.
- Colors are standard (focus on content) or vibrant (emphasize the actions, such as in an edit mode).
- Emphasize one action. Don't use a filled button and a FAB together.
- Never show it with a navigation bar. Use the navigation bar on top-level pages and a toolbar on pages below them.
- Place vertical toolbars on the side opposite the rail. Generally avoid them at compact.

**Tabs**: not for content read in sequence. Don't mix tabs with and without icons. Don't put horizontally swipeable elements inside.

## Input and selection

**Text field**: the Expressive version is fully rounded, has no underline, and keeps the label inside. Don't mix filled and outlined on one page. Leave at least 20dp between fields for error messages. Error text replaces the supporting text rather than adding to it. Set a maximum width on large screens.

**Chip**: filter and input chips have Expressive versions. Corners are 12dp when unselected and full when selected. Use 8dp gaps and labels of 20 characters or fewer. Don't use a filter chip for a single option. Compose code calls the style vibrant or tonal.

**Slider**: values take effect immediately. Tracks are XS 16 / S 24 / M 40 / L 56 / XL 96dp. Inset icons only work on standard sliders with tracks of 40dp or more. Don't make range sliders vertical.

**Menu**: use the vertical menu (standard / vibrant) for new work. Items are at least 48dp. Gaps can separate groups.

**Search**: contained (recommended) or divided. Side margins are 24dp, or 12dp when focused. Use at most two trailing icons.

**Date / time picker**: choose the input method by use case. Allow typing for distant dates such as birthdays.

## Content and containers

**List**: use the Expressive version for new work, either standard (continuous) or segmented (2dp gaps). One / two / three lines = 56 / 72 / 88dp. Align elements across items. A trailing icon shows status and isn't an action; use an icon button for actions.

**Card**: elevated / filled / outlined. If spacing, a headline, or a divider is enough, don't use a card. Don't scroll inside a card or fill it with horizontally swipeable content.

**Divider**: separates groups, not individual items. Skip it if spacing is enough.

**Carousel**: multi-browse, uncontained, uncontained multi-aspect, hero, center-aligned hero, full-screen. Generally show no more than three items at compact.

**Badge**: at most 4 characters, including the +. Don't change the default color.

## Progress

**Loading indicator**: 48dp by default (24-240dp). Use the contained version over content and for pull-to-refresh. Don't use it as decoration. If a process will later show progress, don't start with this; use an indeterminate progress indicator from the start.

**Progress indicator**: linear / circular. The wavy shape is optional, for more expressive moments. Show one overall indicator for a group. Circular is 24-240dp, linear at least 40dp long. Keep the stop indicator, which is there for contrast. Always use the same type for the same process.

## Notifications and interruptions

**Dialog**: at most two actions, with confirm on the right and dismiss on the left. Never disable the dismiss action. Write a specific title, not "Are you sure?". Don't use dialogs for minor messages.

**Snackbar**: one line, or up to two on mobile. No icons, links, or filled buttons. Good for undo.

**Bottom sheet**: 28dp top corners, 640dp maximum width. Don't put primary content in it.
