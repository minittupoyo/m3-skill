# Jetpack Compose

Targets `androidx.compose.material3:material3:1.5.0` (stable, 2026-11-18). The code examples were compiled against this version. Imports are omitted.

Contents: [Dependencies](#dependencies) / [Pitfalls](#pitfalls) / [Old and new composables](#old-and-new-composables) / [Theme](#theme) / [Buttons](#buttons) / [FAB menu](#fab-menu) / [Navigation](#navigation) / [Bars](#bars) / [Lists and menus](#lists-and-menus) / [Input](#input) / [Progress](#progress) / [Shape and motion](#shape-and-motion) / [Checking APIs](#checking-apis)

## Dependencies

```kotlin
// build.gradle.kts
implementation(platform("androidx.compose:compose-bom:2026.12.00")) // material3 1.5.0
implementation("androidx.compose.material3:material3")
implementation("androidx.compose.material3:material3-adaptive-navigation-suite")
```

On 1.4 or earlier, the Expressive APIs below may be missing, experimental, or have different parameters. Ask whether upgrading is OK, or write against that version's source.

## Pitfalls

**Wrong names.** The 1.5.0 release notes mention names that don't exist. The right-hand column is what the source has.

| Wrong | Right |
|---|---|
| `SplitButton` | `SplitButtonLayout` + `SplitButtonDefaults.LeadingButton` / `TrailingButton` |
| `WavyLinearProgressIndicator` | `LinearWavyProgressIndicator` |
| `WavyCircularProgressIndicator` | `CircularWavyProgressIndicator` |
| `FloatingToolbar` | `HorizontalFloatingToolbar` / `VerticalFloatingToolbar` |
| `DockedToolbar` | `FlexibleBottomAppBar` |
| `materialExpressTheme` | `MaterialExpressiveTheme` |

**`MaterialExpressiveTheme` doesn't pick a dark theme for you.** Without `colorScheme` it always uses `expressiveLightColorScheme()`. There is no expressive dark scheme; pass `darkColorScheme()`.

**In 1.5.0, `Typography()` has no effective emphasized styles.** With `Typography()` or `Typography(bodyLarge = ...)`, the `*Emphasized` styles are copies of the baseline ones, so nothing looks different. `Typography(fontFamily = ...)` gives the correct values (fixed in 1.6.0-alpha03). The default typography in `MaterialExpressiveTheme` has the same problem, so pass it explicitly.

**`Button` only morphs if you pass `shapes`.** The `shape` (singular) overload keeps its shape when pressed.

**Still experimental in 1.5.0**
- `ExperimentalMaterial3ExpressiveApi`: `LoadingIndicator`, `ContainedLoadingIndicator`, `MaterialShapes`, `toShape` / `toPath`
- `ExperimentalMaterial3Api`: `ModalBottomSheet`, `BottomSheetScaffold`, `SheetState`, `TooltipBox`, `AppBarWithSearch`, `carouselParallaxScrollEffect`

`ButtonGroup`, `ToggleButton`, `WideNavigationRail`, `HorizontalFloatingToolbar`, and most others need no `@OptIn`.

**Deprecated calls in 1.5.0**
- `Slider(value, onValueChange)` → `Slider(state = rememberSliderState(...), onValueChange = ...)`
- `ListItem(headlineContent = ...)` → `ListItem { Text(...) }`
- `rememberModalBottomSheetState` → `rememberBottomSheetState(initialValue, enabledValues)`
- `TabRow` → `PrimaryTabRow` / `SecondaryTabRow`, `Divider` → `HorizontalDivider`
- `TextField(value, onValueChange)` is deprecated in 1.6. Use the `TextFieldState` overload in new code.

**Spacing tokens aren't public API.** `MaterialTheme.spacing` doesn't exist. Write `dp` values or provide your own `CompositionLocal`.

## Old and new composables

| Old | New |
|---|---|
| `SegmentedButton`, `SingleChoiceSegmentedButtonRow` | `ToggleButton` + `ButtonGroupDefaults.connected*ButtonShapes()` |
| `ModalNavigationDrawer` | `ModalWideNavigationRail` |
| `PermanentNavigationDrawer`, `NavigationRail` | `WideNavigationRail` + `WideNavigationRailItem` |
| `NavigationBar` + `NavigationBarItem` | `ShortNavigationBar` + `ShortNavigationBarItem` |
| `BottomAppBar` | `FlexibleBottomAppBar` |
| `MediumTopAppBar` / `LargeTopAppBar` | `MediumFlexibleTopAppBar` / `LargeFlexibleTopAppBar` |
| `SmallFloatingActionButton` | `FloatingActionButton` (56dp) |
| `LargeFloatingActionButton` | Still fine. `MediumFloatingActionButton` is the size between |
| `ExtendedFloatingActionButton` | `SmallExtendedFloatingActionButton` (also Medium / Large) |
| `AssistChip`, `SuggestionChip` | `OutlinedButton` (XS, square) |
| Indeterminate `CircularProgressIndicator` (under 5 seconds) | `LoadingIndicator` |

Most of the old APIs aren't marked `@Deprecated`, so compiler warnings won't find them. Search by name when migrating.

## Theme

```kotlin
@Composable
fun AppTheme(
    darkTheme: Boolean = isSystemInDarkTheme(),
    dynamicColor: Boolean = true,
    content: @Composable () -> Unit,
) {
    val context = LocalContext.current
    val colorScheme = when {
        dynamicColor && Build.VERSION.SDK_INT >= Build.VERSION_CODES.S ->
            if (darkTheme) dynamicDarkColorScheme(context) else dynamicLightColorScheme(context)
        darkTheme -> darkColorScheme()
        else -> expressiveLightColorScheme()
    }
    MaterialExpressiveTheme(
        colorScheme = colorScheme,
        motionScheme = MotionScheme.expressive(),
        typography = Typography(fontFamily = FontFamily.Default),
        content = content,
    )
}
```

If there is a brand color, replace `darkColorScheme()` and `expressiveLightColorScheme()` with generated schemes. For utilitarian products and existing M3 apps, `MaterialTheme(motionScheme = MotionScheme.standard())` is fine. The new components also work inside `MaterialTheme`.

## Buttons

Start from the height and get shape, padding, text style, and icon size from the `*For` functions. Changing only the height breaks the proportions.

```kotlin
@Composable
fun StartButton(onClick: () -> Unit, modifier: Modifier = Modifier) {
    val height = ButtonDefaults.LargeContainerHeight
    Button(
        onClick = onClick,
        shapes = ButtonDefaults.shapesFor(height),
        contentPadding = ButtonDefaults.contentPaddingFor(height, hasStartIcon = true),
        modifier = modifier.heightIn(min = height),
    ) {
        Icon(Icons.Filled.PlayArrow, contentDescription = null, Modifier.size(ButtonDefaults.iconSizeFor(height)))
        Spacer(Modifier.width(ButtonDefaults.iconSpacingFor(height)))
        Text("Start", style = ButtonDefaults.textStyleFor(height))
    }
}

@Composable
fun FavoriteButton(checked: Boolean, onCheckedChange: (Boolean) -> Unit) {
    FilledTonalIconToggleButton(
        checked = checked,
        onCheckedChange = onCheckedChange,
        shapes = IconButtonDefaults.toggleableShapes(),
    ) {
        Icon(
            if (checked) Icons.Filled.Favorite else Icons.Outlined.FavoriteBorder,
            contentDescription = "Favorite",
        )
    }
}
```

Single-select connected button group, replacing the segmented button. There is no dedicated composable; build it from `Row` and `ToggleButton`.

```kotlin
@Composable
fun ViewModeSelector(options: List<String>, selectedIndex: Int, onSelect: (Int) -> Unit) {
    Row(
        Modifier.fillMaxWidth().widthIn(max = 600.dp).selectableGroup(),
        horizontalArrangement = Arrangement.spacedBy(ButtonGroupDefaults.ConnectedSpaceBetween),
    ) {
        options.forEachIndexed { index, label ->
            ToggleButton(
                checked = index == selectedIndex,
                onCheckedChange = { onSelect(index) },
                shapes = when (index) {
                    0 -> ButtonGroupDefaults.connectedLeadingButtonShapes()
                    options.lastIndex -> ButtonGroupDefaults.connectedTrailingButtonShapes()
                    else -> ButtonGroupDefaults.connectedMiddleButtonShapes()
                },
                modifier = Modifier.weight(1f).semantics { role = Role.RadioButton },
            ) { Text(label, maxLines = 1) }
        }
    }
}
```

Standard button group. `clickableItem` and `toggleableItem` have the neighbor-width animation built in. For your own buttons, use `customItem` with `Modifier.animateWidth(interactionSource)` and pass the same `interactionSource` to the button.

```kotlin
@Composable
fun PlaybackControls(playing: Boolean, onPlayingChange: (Boolean) -> Unit, onPrevious: () -> Unit, onNext: () -> Unit) {
    ButtonGroup(
        overflowIndicator = { menuState -> ButtonGroupDefaults.OverflowIndicator(menuState) },
    ) {
        clickableItem(onClick = onPrevious, label = "Previous")
        toggleableItem(checked = playing, onCheckedChange = onPlayingChange, label = if (playing) "Pause" else "Play", weight = 1f)
        clickableItem(onClick = onNext, label = "Next")
    }
}
```

Split button.

```kotlin
@Composable
fun SaveSplitButton(onSave: () -> Unit, onSaveAs: () -> Unit) {
    var expanded by rememberSaveable { mutableStateOf(false) }
    Box {
        SplitButtonLayout(
            leadingButton = {
                SplitButtonDefaults.LeadingButton(onClick = onSave) { Text("Save") }
            },
            trailingButton = {
                SplitButtonDefaults.TrailingButton(
                    checked = expanded,
                    onCheckedChange = { expanded = it },
                    modifier = Modifier.semantics {
                        contentDescription = "More save options"
                        stateDescription = if (expanded) "Expanded" else "Collapsed"
                    },
                ) {
                    val rotation by animateFloatAsState(if (expanded) 180f else 0f, label = "arrow")
                    Icon(
                        Icons.Filled.KeyboardArrowDown,
                        contentDescription = null,
                        Modifier.size(SplitButtonDefaults.TrailingIconSize).graphicsLayer { rotationZ = rotation },
                    )
                }
            },
        )
        DropdownMenu(expanded = expanded, onDismissRequest = { expanded = false }) {
            DropdownMenuItem(text = { Text("Save as") }, onClick = { expanded = false; onSaveAs() })
        }
    }
}
```

## FAB menu

```kotlin
@Composable
fun CreateMenu(items: List<Pair<ImageVector, String>>, onSelect: (Int) -> Unit, modifier: Modifier = Modifier) {
    var expanded by rememberSaveable { mutableStateOf(false) }
    BackHandler(expanded) { expanded = false }
    FloatingActionButtonMenu(
        expanded = expanded,
        modifier = modifier,
        button = {
            ToggleFloatingActionButton(
                checked = expanded,
                onCheckedChange = { expanded = it },
                modifier = Modifier.semantics {
                    traversalIndex = -1f
                    contentDescription = "Create menu"
                    stateDescription = if (expanded) "Expanded" else "Collapsed"
                },
            ) {
                val icon by remember {
                    derivedStateOf { if (checkedProgress > 0.5f) Icons.Filled.Close else Icons.Filled.Add }
                }
                Icon(
                    rememberVectorPainter(icon),
                    contentDescription = null,
                    with(ToggleFloatingActionButtonDefaults) { Modifier.animateIcon({ checkedProgress }) },
                )
            }
        },
    ) {
        items.forEachIndexed { index, (icon, label) ->
            FloatingActionButtonMenuItem(
                onClick = { expanded = false; onSelect(index) },
                icon = { Icon(icon, contentDescription = null) },
                text = { Text(label) },
            )
        }
    }
}
```

`FloatingActionButtonMenu` has its own padding. Putting it in `Scaffold`'s `floatingActionButton` slot doubles that padding, so overlay it in a `Box` at `Alignment.BottomEnd`.

## Navigation

The overload with `navigationItems` switches by window size between `ShortNavigationBar` (compact), `ShortNavigationBar` with horizontal items (short windows and tabletop posture), and `WideNavigationRail` (everything else). The `navigationSuiteItems` overload gives the older bar and rail.

```kotlin
@Composable
fun AppScaffold(destinations: List<Pair<ImageVector, String>>, selected: Int, onSelect: (Int) -> Unit, content: @Composable () -> Unit) {
    NavigationSuiteScaffold(
        navigationItems = {
            destinations.forEachIndexed { index, (icon, label) ->
                NavigationSuiteItem(
                    selected = index == selected,
                    onClick = { onSelect(index) },
                    icon = { Icon(icon, contentDescription = null) },
                    label = { Text(label) },
                )
            }
        },
        content = content,
    )
}
```

For an expandable rail, use `WideNavigationRail` directly and call `expand()` / `collapse()` on `rememberWideNavigationRailState()`. Pass `state.targetValue == WideNavigationRailValue.Expanded` as each item's `railExpanded`. To replace a drawer, use `ModalWideNavigationRail` with `hideOnCollapse = true`.

## Bars

```kotlin
@Composable
fun DetailScreen(title: String, subtitle: String, onBack: () -> Unit, onEdit: () -> Unit, onShare: () -> Unit, body: @Composable (PaddingValues) -> Unit) {
    val appBar = TopAppBarDefaults.exitUntilCollapsedScrollBehavior()
    val toolbar = FloatingToolbarDefaults.exitAlwaysScrollBehavior(FloatingToolbarExitDirection.Bottom)
    Scaffold(
        modifier = Modifier.nestedScroll(appBar.nestedScrollConnection).nestedScroll(toolbar),
        topBar = {
            MediumFlexibleTopAppBar(
                title = { Text(title, maxLines = 2) },
                subtitle = { Text(subtitle) },
                navigationIcon = {
                    IconButton(onClick = onBack) { Icon(Icons.AutoMirrored.Filled.ArrowBack, "Back") }
                },
                scrollBehavior = appBar,
            )
        },
    ) { padding ->
        Box(Modifier.fillMaxSize()) {
            HorizontalFloatingToolbar(
                expanded = true,
                colors = FloatingToolbarDefaults.vibrantFloatingToolbarColors(),
                scrollBehavior = toolbar,
                modifier = Modifier
                    .align(Alignment.BottomCenter)
                    .padding(bottom = padding.calculateBottomPadding())
                    .offset(y = -FloatingToolbarDefaults.ScreenOffset)
                    .zIndex(1f),
            ) {
                IconButton(onClick = onShare) { Icon(Icons.Filled.Share, "Share") }
                FilledIconButton(onClick = onEdit) { Icon(Icons.Filled.Edit, "Edit") }
            }
            body(padding)
        }
    }
}
```

The toolbar comes before the body, with `zIndex` to keep it in front, so that focus moves from the toolbar to the body.

## Lists and menus

```kotlin
@Composable
fun SelectableList(items: List<String>, selected: Int, onSelect: (Int) -> Unit) {
    LazyColumn(
        Modifier.selectableGroup(),
        verticalArrangement = Arrangement.spacedBy(ListItemDefaults.SegmentedGap),
    ) {
        itemsIndexed(items) { index, item ->
            SegmentedListItem(
                selected = index == selected,
                onClick = { onSelect(index) },
                shapes = ListItemDefaults.segmentedShapes(index = index, count = items.size),
                leadingContent = { RadioButton(selected = index == selected, onClick = null) },
            ) { Text(item) }
        }
    }
}

@Composable
fun SortMenu(expanded: Boolean, onDismiss: () -> Unit, options: List<String>, selected: Int, onSelect: (Int) -> Unit) {
    DropdownMenuPopup(expanded = expanded, onDismissRequest = onDismiss) {
        DropdownMenuGroup(shapes = MenuDefaults.groupShape(index = 0, count = 1)) {
            options.forEachIndexed { index, label ->
                SelectableDropdownMenuItem(
                    selected = index == selected,
                    onClick = { onSelect(index); onDismiss() },
                    text = { Text(label) },
                    shapes = MenuDefaults.itemShape(index, options.size),
                    selectedLeadingIcon = { Icon(Icons.Filled.Check, contentDescription = null) },
                )
            }
        }
    }
}
```

With several groups, put `Spacer(Modifier.height(MenuDefaults.GroupSpacing))` between them.

## Input

```kotlin
@Composable
fun NameField(state: TextFieldState, error: String?) {
    TextField(
        state = state,
        label = { Text("Name") },
        lineLimits = TextFieldLineLimits.SingleLine,
        isError = error != null,
        supportingText = error?.let { { Text(it) } },
        shape = TextFieldDefaults.roundedShape,
        colors = TextFieldDefaults.tonalColors(),
    )
}

@Composable
fun VolumeSlider(initial: Float, onChange: (Float) -> Unit) {
    val state = rememberSliderState(value = initial)
    Slider(state = state, onValueChange = onChange, modifier = Modifier.semantics { contentDescription = "Volume" })
}

@Composable
fun FilterOption(selected: Boolean, onClick: () -> Unit, label: String) {
    FilterChip(
        selected = selected,
        onClick = onClick,
        label = { Text(label) },
        shapes = FilterChipDefaults.shapes(),
    )
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun OptionsSheet(onDismiss: () -> Unit, content: @Composable ColumnScope.() -> Unit) {
    ModalBottomSheet(
        onDismissRequest = onDismiss,
        sheetState = rememberBottomSheetState(
            initialValue = SheetValue.Hidden,
            enabledValues = setOf(SheetValue.Hidden, SheetValue.Expanded),
        ),
        content = content,
    )
}
```

For `OutlinedTextField`, use `OutlinedTextFieldDefaults.roundedShape` / `tonalColors()` and also pass `labelPosition = TextFieldLabelPosition.Inside()`.

## Progress

```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun RefreshableContent(refreshing: Boolean, onRefresh: () -> Unit, content: @Composable BoxScope.() -> Unit) {
    val state = rememberPullToRefreshState()
    PullToRefreshBox(
        isRefreshing = refreshing,
        onRefresh = onRefresh,
        state = state,
        indicator = {
            PullToRefreshDefaults.LoadingIndicator(state, refreshing, Modifier.align(Alignment.TopCenter))
        },
        content = content,
    )
}

@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun UploadStatus(progress: (() -> Float)?) {
    if (progress == null) {
        LoadingIndicator(Modifier.semantics { contentDescription = "Loading" })
    } else {
        LinearWavyProgressIndicator(progress = progress, modifier = Modifier.fillMaxWidth())
    }
}
```

- Pass `progress` as a lambda. The overload that takes a value is deprecated and recomposes more.
- Also provide a refresh button, for example in the app bar, for people who can't perform the pull gesture.
- If progress becomes known partway through, don't switch from `LoadingIndicator`; use an indeterminate `LinearWavyProgressIndicator()` from the start.

## Shape and motion

```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun Avatar(painter: Painter, name: String) {
    Image(
        painter,
        contentDescription = name,
        contentScale = ContentScale.Crop,
        modifier = Modifier.size(56.dp).clip(MaterialShapes.Cookie9Sided.toShape()),
    )
}

@Composable
fun ExpandableCard(expanded: Boolean, onClick: () -> Unit, content: @Composable ColumnScope.() -> Unit) {
    val corner by animateDpAsState(
        if (expanded) 28.dp else 12.dp,
        MaterialTheme.motionScheme.defaultSpatialSpec(),
        label = "corner",
    )
    val color by animateColorAsState(
        if (expanded) MaterialTheme.colorScheme.secondaryContainer else MaterialTheme.colorScheme.surfaceContainer,
        MaterialTheme.motionScheme.defaultEffectsSpec(),
        label = "color",
    )
    Card(
        onClick = onClick,
        shape = RoundedCornerShape(corner),
        colors = CardDefaults.cardColors(containerColor = color),
        modifier = Modifier.animateContentSize(MaterialTheme.motionScheme.defaultSpatialSpec()),
        content = content,
    )
}
```

Avoid hard-coded specs such as `tween(300)`; take them from `MaterialTheme.motionScheme` so everything follows when the scheme changes. `MaterialTheme.shapes` also has `largeIncreased`, `extraLargeIncreased`, and `extraExtraLarge`.

The 35 `MaterialShapes`: Circle, Square, Slanted, Arch, Fan, Arrow, SemiCircle, Oval, Pill, Triangle, Diamond, ClamShell, Pentagon, Gem, Sunny, VerySunny, Cookie4Sided, Cookie6Sided, Cookie7Sided, Cookie9Sided, Cookie12Sided, Ghostish, Clover4Leaf, Clover8Leaf, Burst, SoftBurst, Boom, SoftBoom, Flower, Puffy, PuffyDiamond, PixelCircle, PixelTriangle, Bun, Heart

## Checking APIs

If you're unsure of a signature, or the project isn't on 1.5.0, download the official source and samples and check.

```bash
V=1.5.0; B=https://dl.google.com/dl/android/maven2/androidx/compose/material3/material3/$V
curl -sO $B/material3-$V-sources.jar          # implementation and KDoc
curl -sO $B/material3-$V-samples-sources.jar  # official samples
python -m zipfile -e material3-$V-samples-sources.jar samples/
```

Latest versions and changes: https://developer.android.com/jetpack/androidx/releases/compose-material3
