# 2026-12-04: Calm sigil wave, a real wreath

| Field | Value |
|---|---|
| Version | v0.149 |
| Project | Per Annum Sound |

## Decisions
Robert: v0.148's outward flow was too fast and jittered; it needs to be smooth and calm. The Christmas station showed no wreath.

## Changes
- **Sigil motion.** v0.148 grew each ring's radius, so every ring's dot count changed as it moved and the dots reshuffled each frame (the jitter), and its speed tracked the music frame by frame. Now the rings and their dots stay fixed and only a soft wave of light travels outward through them (a crest every four rings, the dots swelling a touch on the crest), about one ring every three seconds, a little quicker with the music on a level smoothed over a couple of seconds. About 0.2% of the sigil's pixels change between frames. This is HANDOFF's existing rule: keep dot rows fixed and blend values. Talk's stepped broadcast pulse gave way to the same wave.
- **Christmas wreath.** v0.113's "wreath" was only the outer rings recoloured with scattered red and green dots and didn't read as one. Christmas Vinyl HD's sigil now has a real wreath in place of the outer rings: leaf clusters in four greens with shadows, berries in threes, a red bow tied at the bottom, and a few warm lights fading in and out on their own slow beats.
- Checked: `selfTest.core()` clean; frame-to-frame change measured; the wreath on screen at 1024 px with no layer failures.
