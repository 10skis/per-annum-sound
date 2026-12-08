# v0.192: Facts in the margins can be dismissed

| Field | Value |
|---|---|
| Date | 2026-12-08 |
| Version | v0.192 |

Robert: there was no way to dismiss a fact in the side columns. Clicking the margin scene always turned to the next fact, and clicks inside the console never reached the fact code, so a card could only time out after 15 seconds.

Scene facts are now a toggle: any click while a fact is showing closes it, wherever it lands, and the next click on the scene opens the next fact. Landmark facts in city scenes close on a click in the console too (`cityClick.any` counts every click; `cityClick.n` still counts scene clicks). Tested on Christmas Vinyl at 1864 px: open, close from the console, close from the margin, next fact.

Open question for Robert: what fills the station panel's empty floor on wide screens, where the scene moves to the margins.
