# v0.171: era and genre scenes, station facts, FUSE

| Field | Value |
|---|---|
| Date | 2026-12-04 |
| Version | v0.171 |

## What changed
- **Fact card in the band:** the cause was the band's soft ends, which fade both edges after everything is drawn, the card included, and the water reflection mirrored it too. The card now draws after both, centred in its half and kept clear of the ends.
- **FUSE:** a fourth fact reveal under Display. The beam climbs, the card opens from a line, and the letters flap and settle word by word.
- **Scenes:** sixteen new scenes, drawn as lit dots on a small engine (`vignette`, `VS` sprites, `VG` helpers). They stand on the floor of each margin, or in each half of the panel band on phones, and move with the bass and kick.
  - Chante France 60s: Eiffel Tower, café, jukebox, a 2CV.
  - Chante France 70s: Pompidou Centre, Concorde, mirror ball, dancers.
  - Chante France 80s: Louvre pyramid, Minitel, TGV, neon grid.
  - Italia Anni 60: Riviera umbrellas, Fiat 500, Vespa, sun on the sea.
  - Sheet Music: an orchestra with violins, cellos, piano and conductor, a chandelier and staff notes lit by the spectrum.
  - The other NTS mixtapes each have their own scene.
  - Island Time, Otaku, Poolside and The Pit keep their scenes, now with a band and facts.
- **Facts:** 216 new checked facts, 8 each for 27 stations: the era stations, FIP, KEXP, WFMU, WQXR, WQED, Yumi Co., Irie FM and all 16 mixtapes (verdicts in `app/dev/scene_facts_checked.json`). On city stations, click the sky for a station fact; landmarks keep their own.
- **Dev:** `app/dev/gallery.js` draws scenes side by side at 1:1 for review.

## Not checked
On a real iPhone or Mac. Era imagery is drawn motifs, not photographs.
