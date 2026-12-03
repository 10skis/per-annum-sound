# 2026-12-03: Real landmarks for every city

| Field | Value |
|---|---|
| Version | v0.135 |
| Project | Per Annum Sound |

## Decisions
Robert: give the new stations' cities their iconography, cut the generic buildings "as much as possible and reflect the realities of the city", and add wider cultural symbols of the city or country where they fit, "US especially".

## Changes
- Every station city now has a drawn skyline: 42 new plans, 78 cities in all, so none fall back to a skyline grown from its name. North Pole keeps its own scene.
- About 40 new shapes:
  - Buildings: mosques with two or four minarets, a Maghreb square minaret, Qutub Minar, the Lotus Temple, Galata Tower, Budapest's Parliament, Willis and Hancock, Marina City, the Renaissance Center, capitol domes, the Superdome, Bank of China, Nashville's AT&T "Batman" building, Moses Mabhida Stadium, a Spanish mission, Týn Church, Big Ben.
  - Bridges: Tower Bridge, cantilever, cable-stayed, stone-arched, and Memphis's M.
  - Cultural symbols: a streetcar, a steamboat, a guitar, a tipi, a totem pole, a lighthouse, a yurt, a junk, a sailboat, an oil derrick, a classic car, cypress, oak and baobab trees, a barn, a silo, a country church, and the African Renaissance Monument.
- Generic blocks in the existing 36 cities replaced with named buildings where real ones fit. Examples: Paris gets the Panthéon, Notre-Dame, the Arc de Triomphe and Les Invalides; London gets Big Ben and Tower Bridge; New York gets the Woolworth Building and One Vanderbilt; Lisbon gets Tram 28. A few plain blocks stay as ordinary city fabric.
- Palms redrawn with a solid trunk and broad fronds so they read at margin size.
- Ordinary things (trees, barns, boats, the streetcar and others) are excluded from the sigil emblem, so a city's sigil shows its landmark.
- Checked: every plan builds without error in a gallery of all 78; each new city reviewed by eye at margin size; London in the panel's band; `selfTest.core()` clean with 129 stations.
