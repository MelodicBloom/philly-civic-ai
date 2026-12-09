# Flourishing Earth: recovery acceptance and local repair

**Scope.** This is the recovered Ocean Intelligence portable dashboard, not Agrarian Futures, D22 implementation, a live feed, or a scientific result. The original Library HTML (78,994 bytes) was byte-pinned and left unchanged. An explicitly separate 80,041-byte repair candidate was tested; nothing was deployed.

| Check | Original | Local repair |
|---|---|---|
| Keyboard temperature/anomaly toggle and monthly disclosure | Pass | Pass |
| Anomaly chart labels vs tabular monthly row values | All 12 match | All 12 match |
| Provenance drawer, initial focus, Escape dismissal | Pass | Pass |
| Modal focus containment and return to opener | Tab escape and no restored focus | Tab/Shift+Tab stay in; Escape restores focus |
| Four-row regional CSV vs embedded regional values | Exact match | Exact match, matching original CSV digest |
| Separate invalid copy with health=999 | Numeric error surfaced, but CSV still downloaded the bad value | Numeric error surfaced and CSV control disabled; handler also gates export |
| Page-level horizontal overflow; uncaught page errors | 0 px; none | 0 px; none |

The chart is a 12-month illustrative series; the CSV exports four **regional sample records**, not that series. The drawer states the shared source and verification boundary. Observation date and methodology were not supplied. CSV metadata says demonstration and scientifically unverified; NOAA and GCRMN links are references only. No pipeline was connected.

Both runs used software Chromium 158 with desktop 1440×1000 and touch-context 390×844, reduced motion, and loopback-only traffic. Two external requests were blocked in each context. This is not a physical device, screen reader, other-browser, production, or environmental science acceptance report.

## Review candidate

- Restores focus to the trigger on dismissal and wraps forward/backward Tab inside the existing dialog.
- Keeps the compact source button named in the mobile accessibility tree.
- Disables the example-export buttons and guards the handler whenever the existing numeric validator reports failure.
- Does not change any dataset, chart, CSV schema, adapter, or product architecture.

Original SHA-256: `32cd0916c65afd56b9ef1b0e5c2e80175140049b084a68d976facdb4740503d5`

Candidate SHA-256: `ccc67c56677aa9e8af8bfe305f1f86ba0c810c1acaf02405a9abe5fa62d87d57`

Review the candidate HTML in a browser. The bundle includes labeled baseline and candidate evidence, exact bytes, patch generator and Playwright script. Run `python proof.py` for the baseline or `python proof.py --candidate` for the repair (Playwright and `/tmp/chromium` required).
