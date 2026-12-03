# 2026-12-02: Electronic and Hip-hop themes, original Christmas characters

| Field | Value |
|---|---|
| Version | v0.113 |
| Project | Per Annum Sound |

## Decisions
From `mockups/genre-electronic-hiphop.html`, over two rounds. Electronic: rave diamonds, with a subtle run of lasers of different sizes fired one after another. Hip-hop: Xerox flyer dots. Robert rejected the made-up New York walk-ups: the Hip-hop scene now draws each station's real city. Only two stations are in the family, Reprezent (London) and Chillhop Radio (Berlin). Snoopy and Woodstock replaced with original characters.

## Changes
- Genre dot styles (`dot:` on a `GENRE_THEMES` entry): the sigil, halftone art and Spectrum bars draw in the genre's dot. None of the eight Electronic or Hip-hop stations has halftone art; they all show the sigil, so the sigil carries the style.
- Electronic (`dot: "rave"`): diamonds; six lasers a bar (`LASERS`), running only while playing; crossed diamonds swell and turn cyan. Scene `FX.club` replaces `FX.pulse`: light-rig columns on the real bands, three-depth haze, corner beams at the peak, all following club hours in the station's time.
- Hip-hop (`dot: "xerox"`): round dots with a misprinted orange pass. Scene `FX.street`: `SKYLINES` per city (London: St Paul's, BT Tower, Walkie-Talkie, Gherkin, Shard, estates; Berlin: Brandenburg Gate, Rotes Rathaus, Fernsehturm, Oberbaum Bridge, Plattenbau; plain blocks elsewhere), estate windows by local time, sodium lamps after sunset, speaker stack on the bass.
- Christmas: a terrier in a scarf, a wrapped gift and a robin replace Snoopy, his doghouse and Woodstock.
- Checked: headless renders at 1600 and 2400 px for Rinse, Reprezent, Chillhop and Christmas Vinyl; `selfTest.core()` clean (20 displays, 79 stations).
