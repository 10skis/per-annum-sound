# 2026-12-04: Landmark facts checked

| Field | Value |
|---|---|
| Version | v0.167 |
| Project | Per Annum Sound |

## Decisions
From the restart brief: check the 140 pending facts by web search, then ship the ones that hold up.

## Changes
- **All 140 checked.** One checker searched each claim: 124 confirmed as written, 16 corrected, none dropped. All 140 now ship in `static/facts.js`: 342 facts across 73 cities.
- **Corrections.** Torre Reforma won the 2018 International Highrise Award, not CTBUH's top award. Both Poolbeg stacks are about 207 m. Harbour Centre's deck is about 168 m up. Denali now mentions Mount McKinley. Nashville's Parthenon is the 1920s concrete rebuild. The Spire says a republican bomb, not the IRA. The GPO drops the steps. Fisher Building's gold leaf is in the past tense. The rest soften disputed dates or heights (LA City Hall, Wat Arun, Congress Column, Berliner Dom, St Paul's Melbourne, St Joseph's Hanoi, Ala-Too guard, Huaca Pucllana).
- **Records.** `app/dev/facts_pending.json` removed; each verdict, its reason and source domain are in `app/dev/facts_checked.json`.
- Checked in the browser: 342 facts load, corrected text shows, no failed requests.
