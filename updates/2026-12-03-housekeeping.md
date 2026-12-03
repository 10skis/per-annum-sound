# 2026-12-03: Feature guide, code guide, review

| Field | Value |
|---|---|
| Version | v0.140 |
| Project | Per Annum Sound |

## Decisions
Robert asked for the housekeeping to-do: a feature guide, a code guide, and a review for patched-on and overly clever code. Clear-cut findings are fixed; the rest wait on Robert (`docs/CODE.md`, "Open: owner's call").

## Changes
- `docs/FEATURES.md`: every feature from the listener's side, with keys.
- `docs/CODE.md`: the page in file order, the city layer and holidays, the build and data scripts, testing, and the review.
- Review: five passes over the repo, each finding checked against the code. Fixed:
  - Sigil rings were drawn twice since v0.113, the plain-amber original over the themed pass, so genre sigils lost their colours (the Christmas sigil's berries, Ambient's fade). Removed the old pass.
  - The dial buzzed twice per station and redrew the tape twice.
  - The tape's group bands used the switches' `.seg` class; now `.tband`.
  - Six local average helpers now use one `avgOf`; the grid-cell hash is one `hash2`.
  - Dead code: an unused backdrop field, `s.lvl`, `--wide`, an unmatched CSS rule, `typeof` guards, the server players' `resume()`, unused parameters.
  - Stale comments and docs: presets, galaxy range, signal panel, Hip-hop and `SKY_SHAPES` headers, README and app README (the Pi, Netlify, setup via `requirements.txt`), `art.py`, `check_streams.py`.
- Checked: `selfTest.core()` clean with 129 stations; sigils rendered for default, Christmas, jazz, indie and ambient; the tape shows its bands; Python files parse.
