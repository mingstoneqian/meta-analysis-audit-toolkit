# Meta-analysis Audit Toolkit

[![CI](https://github.com/mingstoneqian/meta-analysis-audit-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/mingstoneqian/meta-analysis-audit-toolkit/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Small, dependency-free Python CLI for checking numbers that commonly drift between a systematic-review manuscript, supplement, figures, and tables.

## Features
- PRISMA count reconciliation
- Effect-size confidence interval, midpoint, SE-from-CI, and approximate p-value checks
- Heterogeneity audit: Q, I², DerSimonian-Laird tau², fixed/random pooled checks
- RoB/GRADE controlled-vocabulary and sample-size validation
- Markdown or JSON reproducibility reports
- Synthetic examples only; no patient data

## Install
```bash
git clone https://github.com/mingstoneqian/meta-analysis-audit-toolkit.git
cd meta-analysis-audit-toolkit
python -m pip install -e .
```

## Quick start
```bash
meta-audit prisma examples/prisma.json
meta-audit effects examples/effects.csv
meta-audit heterogeneity examples/effects.csv
meta-audit tables examples/effects.csv
meta-audit report examples/report_config.json --format markdown --out audit-report.md
```

## Input formats
Effects CSV columns: `study,estimate,ci_low,ci_high,se,rob,grade,n_intervention,n_control`. `se` is optional when CI is present.

## Scope and limits
This is an audit aid, not a replacement for prespecified statistical analysis, independent extraction, risk-of-bias judgment, or GRADE assessment. Approximate p-values assume normal approximation.

## Citation
See `CITATION.cff`. Author: Ikken Aisin, ORCID 0000-0002-7446-265X.

## License
MIT.
