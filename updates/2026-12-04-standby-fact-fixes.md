# 2026-12-04: StandBy, fact fixes

| Field | Value |
|---|---|
| Version | v0.170 |
| Project | Per Annum Sound |

## Decisions
Robert, from the phone and Mac: facts could open out of sight in the city band; the docked player came up late; drop volume on phones; help still too big; yes to all four refinements; build all three landscape views.

## Changes
- **Facts in the band.** A card no longer opens above the band's top edge. In the band it drops in from the top of the half away from the landmark (full width on a phone), so it is never over the landmark's name or out of sight.
- **Cards name their subject.** A dim first line names the landmark, or the station on a scene card.
- **Scene facts on phones.** Tap the band on Christmas Vinyl, The Fan, Sleeping Pill or Nightride for the next fact.
- **First-time hint.** "Click a landmark for a fact" beside the city's name, and "Click the scene for a fact" in a scene's corner, until the first fact is read.
- **Docked player** comes up as soon as PLAY/STOP scrolls away, not once the whole now-playing panel has gone.
- **No volume on phones.** The bar and the hardware-buttons note are gone; the phone's own buttons do it.
- **Help on phones** drops the keyboard list, so it fits.
- **Display key.** On phones the header's display key (LUN, ECL, SOL) and the ? are drawn as outlined keys, so they read as things to tap.
- **StandBy.** A phone on its side becomes a glance screen. CLOCK: the time fills the screen over a live spectrum, with the date and station beneath. STATION: the art on the left; the station, what's on, the time and the city's local time and weather on the right. SCENE: the city band (or the station's own scene) across the screen with the time over it. Swipe sideways to change view, tap to go back to the console until the phone next turns. The view is remembered and can be set under Display → Phone on its side.
- Checked in the browser at 812 x 375 (all three views) and 375 x 812 (band fact card in view, docked player, no volume).
