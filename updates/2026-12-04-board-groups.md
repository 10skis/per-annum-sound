# 2026-12-04: Board grouped by sound

| Field | Value |
|---|---|
| Version | v0.145 |
| Project | Per Annum Sound |

## Decisions
With 129 stations, Genre Radio (38) and Deep Cuts (40) had grown too big. Robert approved regrouping the board by sound.

## Changes
- The board's radio groups now come from each station's genre: Community (34), Jazz, soul and global (26), Indie and folk (17), Electronic, with hip-hop and ambient (15), Oldies and classical (9), Talk (10). NTS Live and Infinite Mixtapes stay as they were. The dial order follows the new groups.
- `catalog.py` owns the genre families (`FAMILIES`) and the board groups (`BOARD`), and gives each station its `family`; the page reads that instead of keeping its own copy of the rules, so the build, the server and the page agree.
- `stations.yaml` keeps one Radio list (the old group headers became comments).
- Columns hold about 43 rows each; the galaxy's four arms are the four biggest groups, with Talk and Oldies round the core.
- Checked: `selfTest.core()` clean with 129 stations; the board in three columns; the galaxy builds with arms of 34, 17, 26 and 15.
