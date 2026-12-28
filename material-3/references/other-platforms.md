# Android Views / Web / Flutter

## Android Views (MDC-Android)

1.14.0 is the final stable feature release for Views; only critical fixes follow. New features come only to Compose, so recommend Compose for new screens. For existing Views apps:

```kotlin
implementation("com.google.android.material:material:1.14.0")
```

```xml
<style name="Theme.MyApp" parent="Theme.Material3Expressive.DynamicColors.DayNight.NoActionBar" />
```

- Expressive styles (`Widget.Material3Expressive.*`) require a `Theme.Material3Expressive.*` theme. They don't work with `Theme.Material3.*`.
- Changing the theme changes every screen. Tell the user what needs retesting.
- For custom motion, use the spring attributes `?attr/motionSpring{Fast,Default,Slow}{Spatial,Effects}`.
- Details: https://github.com/material-components/material-components-android/tree/master/docs

## Web

`@material/web` is in maintenance mode and doesn't implement Expressive. The options are:

| Situation | Approach |
|---|---|
| Already using `@material/web` | Fine to keep, within baseline M3 |
| Angular | Angular Material |
| New project, or wants an Expressive look | Apply the tokens in `assets/m3-tokens.css` to accessible components from the framework in use |

Tell the user that there are no official Expressive components and that recreating them means custom work.

### Token CSS

`assets/m3-tokens.css` contains only `:root` variables. The colors are the baseline purple, so replace `--md-sys-color-*` with your own scheme (generate it with `@material/material-color-utilities` or Material Theme Builder). It supports both themes through `light-dark()` and follows `color-scheme`.

```css
.button-primary {
  min-height: 56px;
  padding-inline: var(--md-sys-measurement-space300);
  border: 0;
  border-radius: 28px;
  background: var(--md-sys-color-primary);
  color: var(--md-sys-color-on-primary);
  font: var(--md-sys-typescale-emphasized-title-medium);
  letter-spacing: var(--md-sys-typescale-emphasized-title-medium-tracking);
  transition: border-radius var(--md-motion-expressive-fast-spatial);
}
.button-primary:active {
  border-radius: var(--md-sys-shape-corner-medium);
}
.button-primary:focus-visible {
  outline: 3px solid var(--md-sys-color-secondary);
  outline-offset: 2px;
}
```

- To animate from a round corner, use half the height as the radius. Starting from `9999px`, nothing visibly changes for most of the transition.
- Show hover and pressed with a state layer: the content color at 8% / 10% on top. Don't swap the background for a different color.
- Spatial curves overshoot, so use `--md-motion-*-effects` for color and opacity.
- For gestures and interruptible motion, a library that handles springs directly works better than curves. Use the values in `foundations.md`.
- Breakpoints are 600 / 840 / 1200 / 1600px.
- `@material/web` reads the color and shape variables under the same names. For type it uses individual variables such as `--md-sys-typescale-body-medium-size`, so set those separately from the `font` shorthands in this CSS. It doesn't support `--md-ref-palette` or `--md-sys-motion`.
- On the web, present a FAB menu as a regular menu. Show a tooltip when hovering an icon button.

## Flutter

Flutter supports original M3 but not Expressive.

- Build the theme with `ThemeData(colorScheme: ColorScheme.fromSeed(seedColor: ...))` and read from `Theme.of(context).colorScheme` / `textTheme`.
- Use M3 widgets such as `NavigationBar`, `NavigationRail`, `FilledButton`, and `SegmentedButton`. There are no official connected button group or expanded rail widgets, so `SegmentedButton` and `NavigationDrawer` remain good choices in Flutter.
- This may change; check with `python scripts/m3_docs.py get develop/flutter`.

## Wear OS and XR

Expressive on Wear OS uses a separate library, Wear Compose Material 3, not `androidx.compose.material3`. Read the design guidance in `foundations/watches` and `foundations/xr/*` with the script.
