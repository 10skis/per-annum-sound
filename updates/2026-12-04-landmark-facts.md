# 2026-12-04: Landmark facts

| Field | Value |
|---|---|
| Version | v0.166 |
| Project | Per Annum Sound |

## Decisions
Robert: on desktop, clicking a landmark's name in the city scene should show a fun fact.

## Changes
- **Click a landmark for a fact.** Pointing still names a landmark; the pointer turns to a hand where a fact exists. A click types the fact out above the name like a teleprinter (about 70 characters a second), wrapped to the margin's width so it never sits over the console. It stays 15 s after the pointer moves on; another click on it or anywhere else puts it away. Works in the city band too (a tap on a phone).
- **Facts.** `static/facts.js` (`window.CITY_FACTS`, city then landmark name), loaded with the page and in the offline cache. 414 named landmarks in 78 cities; one-line facts were drafted for 342, then checked by web search. 202 are confirmed and ship (with about 40 corrected on the way, e.g. Frost Bank Tower is "the Owl Building", not "the Jukebox"; Sky Tower's record is dated to 1997).
- **Pending.** The session's web-search allowance ran out before the rest could be checked. 140 drafts that were only checked from memory wait in `app/dev/facts_pending.json` (not shipped), among them New York, Hanoi, Tangier, Bangkok, Vancouver, Melbourne, Mexico City, Istanbul, Detroit, Dublin, Sydney, Los Angeles, Santiago, Kyiv and Cape Town. Landmarks with no fact show their name as before.
- Checked at 1920 x 1000: click, cursor, typing, wrap, dismissal.
