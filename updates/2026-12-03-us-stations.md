# 2026-12-03: 23 American regional stations

| Field | Value |
|---|---|
| Version | v0.134 |
| Project | Per Annum Sound |

## Decisions
Robert noticed the world station search had found no US stations. A US-only search looked for regional American scenes the board lacked. Following his "add all, bench included" from the world list, all 14 picks and 9 alternates went in.

## Changes
- 23 stations, 129 in all.
  - Genre Radio: WWOZ (New Orleans), WSM (Nashville), WMMT (Appalachia), KRVS (Cajun and zydeco, Lafayette), WEVL (Memphis), WDNA (Miami Latin jazz), WNCW (bluegrass, NC), WMOT (Americana, TN), KJBZ (Tejano, Laredo), KSLO (zydeco, Opelousas).
  - Deep Cuts: WHPK (Chicago), WDET (Detroit), KILI (Lakota, Pine Ridge), KTUH (Honolulu), KUTX (Austin), KALX (Berkeley), KNBA (Alaska Native, Anchorage), KSUT (Southern Ute, Ignacio), KFJC (Los Altos), KCAW (Sitka), KKCR (Kauaʻi), KAZI (Austin), WTUL (New Orleans).
- 20 new places with map codes and time zones. Genre rules now put country, bluegrass and old-time under Indie and folk, and blues, Cajun, zydeco, Tejano and Hawaiian under the global family.
- Checked: each stream's broadcast name read where it gives one. WSM's says "WSM Radio - 650 AM"; KUTX's was playing music, which fits KUTX rather than KUT. Every one played in the app with no error (WHPK buffered slowly). `selfTest.core()` clean with 129 stations.
- Not confirmed: KCAW and KKCR streams don't name themselves; WSM's may not be the official feed. KJBZ and KSLO are commercial.
- Not found: Puerto Rico, Haitian kompa, Gullah and the Mississippi Delta had no working https stream.
