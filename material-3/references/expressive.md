# Designing and reviewing M3 Expressive

Sources: `foundations/usability` and `building-with-m3-expressive` on m3.material.io.

The aim isn't decoration but helping people find what matters sooner. In Google's research, participants spotted key elements up to four times faster in Expressive designs. A flashy screen that buries its main action has failed.

## Start from the screen's goal

1. Write down one main goal and a few secondary ones.
2. Give the main goal the strongest emphasis through size, color, space, and position.
3. Move secondary elements to the `secondary` family or quieter containers.
4. Cover the emphasized element and check that the rest reads calmly.

## Seven tactics

| Tactic | Examples |
|---|---|
| Vary shape | Give only the main action a different corner style. Crop images and avatars with the shape library |
| Differentiate color | Assign primary / secondary / tertiary by role. Build hierarchy with surface tones |
| Guide with type | Use emphasized or larger styles for headings and key numbers |
| Contain | Group related items; give the most important group more space and a brighter surface |
| Move naturally | Spatial springs, shape morphing on press and selection |
| Fit components to context | Change components or the number of actions by breakpoint and situation |
| Combine for a highlight | Hero moment |

Don't use them all at once. Push 2-3 hard on a screen and leave the rest standard.

## Hero moments

A brief, memorable moment that layers several tactics. Limit them to 1-2 in the whole product, for interactions that are either:

- emotionally meaningful (achieving, starting, finishing), or
- central to the product.

Use fewer tactics on secondary screens such as settings, history, and lists.

## Common failures

| Failure | Fix |
|---|---|
| Everything is large and loud | Enlarge only the main action. Make the rest 1-2 sizes smaller, in the secondary family |
| Every action and data point is the same primary color | Primary for actions, secondary for selection, secondary container for data |
| Data shown in mismatched shapes and sizes | Use one shape and size for the same kind of data, evenly spaced |
| Several things move at once | Move only the one that deserves attention |
| Settings are scattered around the screen | Gather them in a list inside a container |
| Decorative shapes with no purpose | Remove any not tied to a state, progress, or an image crop |
| Gradients and glows used to look "expressive" | Express with color roles, size, shape, and springs |

## Making an existing screen Expressive

Work from the smallest impact up, checking after each step.

1. Theme: motion scheme, shapes, and typography including emphasized styles.
2. Replace deprecated components (table in `SKILL.md`).
3. Rework the main action's size and color, and group settings and items.
4. Add shape morphing on press and selection.
5. Create a single hero moment.

Compare with the original side by side: does the main action catch the eye sooner? If you can't tell them apart, step 3 usually didn't go far enough.

## Writing a review

For each finding, give the location, the problem, the principle behind it, and the fix. Order by impact:

1. Accessibility: contrast, 48dp targets, states shown only by color, labels
2. Hierarchy: whether one main goal stands out
3. Misused or deprecated components
4. Hard-coded values instead of tokens
5. Adaptation to window width
6. Too much or too little expression

Check values with `scripts/m3_docs.py` before citing them.
