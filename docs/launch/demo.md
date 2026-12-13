# 60-second demo

Script: `demo.sh` (run from repo root after install). Verified outputs below from the bundled examples.

## Terminal demo script
```bash
./docs/launch/demo.sh
```
It runs, in order: PRISMA check (all passed, difference 0), heterogeneity (k=3 synthetic, I²≈59.8%, DL pooled −0.452, 95% CI −0.769 to −0.135), and writes `audit-report.md`.

## Narration (for GIF/video captions)
1. "Numbers drift between PRISMA flow, tables, and text. This checks them before submission."
2. "PRISMA: 15,153 identified − 7,599 duplicates − 1,216 automation-ineligible = 6,338 screened. Passed."
3. "Effect sizes: CI midpoint, SE-from-CI, approximate p."
4. "Heterogeneity audit: Q, I², tau², pooled check."
5. "One Markdown report to keep with submission records. Synthetic data only in this demo."

## Record a GIF
Option A (asciinema + agg):
```bash
asciinema rec demo.cast -c "./docs/launch/demo.sh"
agg demo.cast docs/demo.gif
```
Option B (terminalizer / OBS / QuickTime): set terminal 100×28, font ≥16pt, run demo.sh, trim pauses, export GIF ≤5 MB, add captions from narration above.
Then add near top of README: `![Demo](docs/demo.gif)` and check it renders on GitHub mobile.

Keep demo honest: label synthetic examples, show a failing check example in v0.2 demo (change one PRISMA count) so users see expected vs observed.
