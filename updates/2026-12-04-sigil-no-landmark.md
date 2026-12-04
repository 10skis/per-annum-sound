# 2026-12-04: Sigils without the landmark

| Field | Value |
|---|---|
| Version | v0.154 |
| Project | Per Annum Sound |

## Decisions
Robert: remove the buildings behind the letters in the middle of the sigils; something else can express regionality in the background (to be chosen).

## Changes
- The city's landmark behind the sigil's code is gone, along with the code that picked and drew it (`sigilEmblem`).
- Checked: `selfTest.core()` clean; WRCT's sigil shows PIT and the rings with nothing behind the letters.
