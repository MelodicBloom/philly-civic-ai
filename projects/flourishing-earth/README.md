# Flourishing Earth · Ocean Intelligence

A portable environmental dashboard and data-provenance specimen. This is a separate project from the repository's Agrarian Futures app; it changes no root route, deployment, or build configuration.

Open [the review candidate](candidate/flourishing-earth-candidate.html) in a browser. The recovered [baseline](source/portable%281%29.html) is preserved separately, byte for byte. See [the review](Flourishing-Earth-Review.md) for SHA-256 pins, the acceptance matrix, and limits.

## What the dashboard proves

- Keyboard chart switching and the monthly disclosure expose matching values.
- The provenance drawer contains keyboard focus and restores it on dismissal.
- The region export contains four illustrative region records, not the twelve monthly chart points.
- A deliberately invalid record still produces a diagnostic, but the repair rejects its CSV export.

The data are demonstration values without verified observation dates or methodology. NOAA and GCRMN are cited references, not connected data feeds. This is not scientific evidence, a live feed, or a public deployment.

## Reproduce the browser review

The included runner uses Python Playwright and a Chromium 158 binary at `/tmp/chromium`; run it in a temporary copy so it does not replace checked-in receipts. In that copy, run `python proof.py` for the baseline and `python proof.py --candidate` for the repair. The receipts record desktop and mobile-sized Chromium runs, not physical-device, screen-reader, or live-site acceptance.
