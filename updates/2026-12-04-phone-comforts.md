# 2026-12-04: Phone comforts

| Field | Value |
|---|---|
| Version | v0.165 |
| Project | Per Annum Sound |

## Decisions
Robert: push v0.164 live and build all five proposed phone comforts.

## Changes
- **Docked player.** On phones, once the now-playing panel scrolls off the top, a slim bar slides up from the bottom: station number, name and city (STANDBY when stopped), ◀ PLAY/STOP ▶. Tap the name to glide back up to the console. The page has room at the bottom so the bar never covers the last row. Desktop never shows it.
- **Station sheet.** Hold a board row (or right-click it on a computer) for its actions: PLAY or STOP, HEART, SHARE, ABOUT, and all twelve preset slots to save it into. A sheet from the bottom on phones, centred on a computer; tap the scrim or Esc to close. The hold doesn't also tune. About now opens for any station, not only the one playing, and SHARE STATION shares the one shown.
- **Keep the screen on.** A new ON/OFF switch in the display panel holds a wake lock while something plays, released when stopped or hidden and taken again on return. Hidden where the browser can't do it.
- **Press feel.** Keys, presets, switches, rows, group heads and hearts sink a pixel while pressed; presets, PLAY/STOP and the board rows tick the haptic.
- **Phones on their side.** Art and tuner on the left; presets, now playing, volume on the right; the displays and the map side by side below.
- **Page width fix (was live).** With the city band on a phone, the now-playing panel kept its 4:1 shape as the band's floor made it taller, so it grew wider than the screen (58 px on a 375 px phone), which knocked the page sideways. It now drops the fixed shape when the band is on.
- Checked at 375 x 812, 844 x 390 and 1440 x 900: dock shows and hides with scroll, sheet hold and right-click, preset save, About for another station, landscape grid, no page overflow, no console errors.
