# Usage

```bash
meta-audit prisma2020 examples/prisma.json
meta-audit effects examples/ratio_effects.csv
meta-audit forest examples/forest.csv
meta-audit template covidence --out covidence.csv
meta-audit import-check covidence.csv --template covidence
meta-audit report examples/report_config.json --format markdown --out audit-report.md
```

Exit code is `1` when a check fails (use `--no-fail` for exploratory runs), `0` when checks pass.
