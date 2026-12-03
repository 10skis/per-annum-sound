# 2026-12-02: Animation pass, rig behind the skyline

| Field | Value |
|---|---|
| Version | v0.115 |
| Project | Per Annum Sound |

## Decisions
Robert asked for Rinse's light rig to sit behind London's skyline and be dimmer than it, and for a sophistication pass on all the animations. I chose the polish items: checking every city by eye, and making motion ease rather than snap.

## Changes
- Electronic: the city now draws in front of the light rig, and the rig is much dimmer than the skyline. Columns rise fast and fall slowly; a cyan peak cap holds, then drops under gravity.
- Hip-hop: speaker cones ride a damped spring on the kick (a push, a slight overshoot, settling).
- City layer: windows fade on and off instead of snapping; aviation lights flash and fade, each on its own beat; planes ease in altitude and use a double white strobe with a steady red light. Changing station cross-fades the old city out while the new one rises in from the horizon and its lights warm up. Landmark names wipe in on an ease and fade out.
- City life: tower lights climb as a soft pulse with a tail; bridge lights run with a bright head and a fading tail; cable cars ease between stations and wait at each; the U1 eases in and out with a headlight; the Eiffel sparkle flashes and fades per light; the Fernsehturm sphere glows from its centre. All dots land on whole pixels, so nothing shimmers.
- Checked: all 36 cities on one contact sheet; station switches across six cities and four genres, frame by frame, without errors; `selfTest.core()` clean; Rinse rendered at 2400 px.
