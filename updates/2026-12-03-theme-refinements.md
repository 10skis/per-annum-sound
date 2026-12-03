# v0.111: Theme refinements, and two mockups

**Date:** 2026-12-03
**Project:** Per Annum Sound

## What changed
- **Cross-fades.** A theme coming or going cross-fades the whole console over 0.9 s on the power curves' easing (the browser's view transition), and the scene layer fades in and out with it. Clicks pass through while it fades; a fade cut short by the next tune is skipped quietly, and only the latest station's look lands. None for reduced motion.
- **Depth.** Rain and snow fall in three depths, far ones small, slow and faint. Rain streaks lean and lengthen with the wind. Snow that reaches the console's top edge settles there in a thin drift, then melts.
- **Weather tints the console.** A colour wash takes the lights toward the sky's hue: cool blue-grey in rain, paler in snow and fog, warm on a clear day, deep blue on a clear night, a little stronger at night. The dark stays dark.
- **Live scenes.** Nightride's floor and horizon pulse on the beat. Yumi's sun sits at its real height for the time there and sets below the city at night; its windows come on through the local evening. Irie's sun crosses on a real arc for the time in Jamaica, rising in the left margin and setting in the right, with rays; at night a pale moon takes the path.
- **Mockup** `mockups/theme-refinements.html` for the two ideas to judge before building: genre dot styles (each family's own dot for the art and displays, now against proposed), and scenes owning the margins (the backdrop folds away and the scene fills the space in layers; the real app in two frames, Yumi, Nightride, Irie and Christmas).

## Why
- Robert wanted the themes brought in line with the console's refinement: the bottom four ideas built, the first two mocked up.

## Verified
- All 79 stations with no errors; cross-fades fire on each theme change; snow settled along the console's edge; the suns read their real times (Yumi midday, Irie evening with the moon); London's drizzle at night tinted the console cooler.
- A separate review found four issues, fixed: a scene coming back within a second of fading out stayed invisible; cross-fades swallowed clicks; Nightride still pulsed with reduced motion; the tint could keep its night boost after dawn or grey the console on a partial reading. Also: Yumi's sun no longer peeks up at night on very wide screens, and Irie leaves the night stars to the weather when it's showing. Testing then showed skipped cross-fades logging errors and, with fast tuning, the risk of an older look landing late; both fixed and retested.
