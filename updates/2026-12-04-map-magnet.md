# 2026-12-04: Map magnet

| Field | Value |
|---|---|
| Version | v0.156 |
| Project | Per Annum Sound |

## Decisions
Robert: EASE isn't what he wanted; the old blob was closer but badly executed. The cursor should act like a magnet. He also didn't know where to compare the hover modes (the display panel, MAP HOVER).

## Changes
- **MAGNET**, now the first choice and the default in MAP HOVER: the dots near the pointer are pulled in toward it like iron filings, each leaving a faint trail back where it came from, and spring back when the pointer moves on. Their own colour: no glow, no swelling.
- The setting moved to a new storage key, so everyone starts on MAGNET; EASE, FOCUS, LOUPE and NONE stay in the row to compare until Robert picks.
- Checked: `selfTest.core()` clean; a close-up over Europe, at rest and with the magnet.
