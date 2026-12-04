# 2026-12-04: Sigil rings flow outward

| Field | Value |
|---|---|
| Version | v0.148 |
| Project | Per Annum Sound |

## Decisions
Robert wanted Mutant Radio's outward-flowing rings on every sigil (v0.144 had built a one-off bloom at start instead, the option picked in the assessment). Keep each genre's look, add the flow wherever it doesn't break a design, and give Ambient a new effect of its own.

## Changes
- Every sigil's rings now run outward from the centre while a station plays, quicker with the music, each fading in at the middle and out at the rim; the genre's look rides on top (diamonds and lasers, flyer dots, bubbles, wobble, glow, engraving, broadcast arcs, The Fan's gold). The start-up bloom stays.
- Kept as they were, because the motion is the design: Christmas Vinyl HD's wreath (berries on the outer rings) and Hip-hop's spinning record.
- Ambient's new effect: the rings stay in place and breathe like a tide, each dot glimmers on its own slow beat, and now and then a dot lifts away as mist.
- Stopped, the rings hold still, as before.
- Checked: `selfTest.core()` clean; sigils rendered at three points in the flow, Talk, Christmas, and Ambient at three moments.
