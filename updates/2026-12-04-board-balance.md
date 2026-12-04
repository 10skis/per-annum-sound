# 2026-12-04: Board balanced

| Field | Value |
|---|---|
| Version | v0.162 |
| Project | Per Annum Sound |

## Decisions
Robert: the station list was lopsided (four group headers on the left, two in each of the others). Rebalance it. He also asked why the continent maps' rivers show as dots under the loupe: answered (v0.157's moving dots come back whole where rivers cut through them in the still picture); the fix waits on his word.

## Changes
- The groups now fill the three columns in board order, balanced by their real height (`balanceGroups`): every column holds at least one group, the tallest column is kept as short as possible, and ties go to the evenest split. It rebalances when a group opens or closes, when the NTS schedule fills in, and when the window's width changes. Collapsed, that's 2, 3 and 3 headers; with NTS Live open, NTS fills the left column and the rest split 3 and 4.
- The fixed column table (`GROUP_COL`) is gone.
- Checked at 1512 px: collapsed, NTS open, NTS and Community open; `selfTest.core()` clean.
