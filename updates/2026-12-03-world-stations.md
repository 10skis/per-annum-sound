# 2026-12-03: 26 stations from the world's gaps

| Field | Value |
|---|---|
| Version | v0.133 |
| Project | Per Annum Sound |

## Decisions
A station search found the board had nothing from South or Central Asia, Turkey, East Asia beyond Japan or the Pacific, almost nothing from Africa or the Middle East, and no non-Western classical, Latin dance or African popular styles. Robert: add all of them, bench included. He also noticed the search found no US stations, so a US-only search for regional American scenes is running next.

## Changes
- 26 stations, 106 in all.
  - Genre Radio: AIR Raagam (Delhi), Medi1 Tarab (Tangier), Top Congo FM (Kinshasa), Ukhozi FM (Durban), Qazaq Radiosy (Almaty), TRT Türkü (Ankara), Niu FM (Auckland), Suara Soneta (Banyuwangi), La 2x4 (Buenos Aires), Radio Folk Peru (Lima), Antena 1 Fado (Lisbon), Radio Laikorempetiko (Athens), Antilles Média Kompa (Pointe-à-Pitre), Kyrgyzstan Obondoru (Bishkek), Radio Progreso (Havana), Nhyira FM (Kumasi).
  - Deep Cuts: Açık Radyo (Istanbul), Hong Kong Community Radio, Radio is a Foreign Country (New Orleans), Tilos Rádió (Budapest), 95bFM (Auckland), InterSpace Sound System (Port Harcourt), Radio Wave (Prague), Radio Aparat (Belgrade), Intergalactic FM (The Hague).
  - Talk Radio: RTS Radio Sénégal Internationale (Dakar).
- 23 new places with map codes and time zones.
- The global theme family now takes the world's popular and traditional styles (tarab, rumba, gqom, dangdut, tango, fado, rebetiko, kompa, highlife and others).
- Checked: every stream answered with audio by curl, and each new station played past 2 seconds in the app with no error. Radiónica (Bogotá) failed in the browser (media error 4) and was left out.
- Not yet: La 2x4 and Radio Laikorempetiko only name themselves generically in their streams, so their identity isn't confirmed by ear. LOCAL maps for the 23 new cities aren't baked yet (`dev/make_local.py`).
