# v0.197: Ibiza, Toronto and Birmingham skylines

| Field | Value |
|---|---|
| Date | 2026-12-12 |
| Version | v0.197 |

## Why
The three cities that came with the house stations (v0.196) had no city plan, so they grew generic towers from their names. Robert: draw them.

## The skylines
| City | Left | Right |
|---|---|---|
| Ibiza | Dalt Vila (walls with bastions, uneven white houses up the hill, the castle and the cathedral's squat bell tower on the plateau), white blocks, a palm | Botafoc Lighthouse (with its beam), a sailboat, Es Vedrà, a palm |
| Toronto | Casa Loma, Old City Hall, Fairmont Royal York, a block | CN Tower, Rogers Centre's dome at its foot, First Canadian Place, Scotia Plaza, TD Centre |
| Birmingham | Old Joe, St Martin in the Bull Ring, Library of Birmingham, Selfridges | The Rotunda, BT Tower, 103 Colmore Row, Council House |

New shapes in `SKY_SHAPES`: `daltvila`, `cntower`, `casaloma`, `selfridges` (its discs drawn anticlockwise so they punch holes in the blob) and `bhamlib`. The Council House reuses `stpauls` (block, dome, lantern).

## Refinement pass
Checked at full resolution in the margins (2560 wide), in the panel band (1440) and on the phone. Dalt Vila took two rounds: first a neat stepped pyramid with a spike, now a broad plateau with the castle and a stocky tower. Toronto's bank towers were lowered so the CN Tower stands well clear. In Birmingham, Selfridges and the Council House read as the same dome until the discs and the classical block went in.

## Facts
All 19 named landmarks have a click fact, each confirmed by web search; sources in `dev/facts_checked.json`. Where sources disagreed on a number (Es Vedrà's height, Old Joe's height, 103 Colmore Row's height) the fact uses something else.
