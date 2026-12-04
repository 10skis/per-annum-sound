# 2026-12-04: A smaller loupe

| Field | Value |
|---|---|
| Version | v0.158 |
| Project | Per Annum Sound |

## Decisions
Robert: LOUPE is almost perfect; it just needs to be smaller.

## Changes
- The loupe's glass is about a third smaller (its falloff radius 18 px, from 28); MAGNET keeps 28.
- A first attempt put a `//` comment inside a declaration, which commented out the rest of the line and stopped the page's script; caught in the local check before any push.
- Checked: `selfTest.core()` clean; the loupe over Europe, borders intact.
