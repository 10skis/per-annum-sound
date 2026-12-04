# 2026-12-04: Temperature on the phone

| Field | Value |
|---|---|
| Version | v0.150 |
| Project | Per Annum Sound |

## Decisions
Robert: add the temperature to the phone.

## Changes
- Phones (under 960 px) show the station's temperature in the header beside the timer; tap it to switch °C and °F, the same setting as the desktop readout. Hidden for stations with no real place, as on desktop.
- One `switchTempUnit()` serves both.
- Checked at 320 px wide: shows 9°C for The Fan and switches to 48°F; the header fits; `selfTest.core()` clean.
