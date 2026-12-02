# v0.104: Scope jitter

**Date:** 2026-12-02
**Project:** Per Annum Sound

## What changed
- The Scope display now eases its band levels over time (rate 8/s, timed by the frame), like Ridges and the Level displays already did. It used the raw levels, which jump every frame and twice as often on a 120 Hz screen.

## Why
- Robert saw the scope jitter on the live site (first seen there with v0.103, since the site had been on v0.47).

## Verified
- Trace movement per frame, simulated from the real level code: median 7.3 px (max 14.8) before, 2.7 px (max 4.4) after at 60 Hz; 6.8 px to 1.5 px at 120 Hz. What's left is the wave's own drift.
- Frame pacing couldn't be measured in the hidden preview pane, so a stutter from dropped frames on the phone isn't ruled out. Needs a look on the phone.
