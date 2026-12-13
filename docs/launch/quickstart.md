# Quickstart

Meta-analysis Audit Toolkit checks numbers that drift between manuscript, supplement, figures, and tables: PRISMA counts, effect-size CIs/SEs, heterogeneity, and RoB/GRADE table values. It is an audit aid, not a replacement for prespecified analysis, independent extraction, RoB judgment, or GRADE assessment.

## Install

From PyPI:

```bash
python -m pip install meta-analysis-audit-toolkit
meta-audit --help
```

For development:

```bash
git clone https://github.com/mingstoneqian/meta-analysis-audit-toolkit.git
cd meta-analysis-audit-toolkit
python -m pip install -e .
meta-audit --help
```
Requires Python 3.10+. No runtime dependencies. Synthetic examples only; do not put patient-level or unpublished confidential data in issues.

## 1. PRISMA reconciliation
```bash
meta-audit prisma examples/prisma.json
```
Checks: identified − duplicates − automation-ineligible = screened; screened − title/abstract exclusions = full-text assessed; assessed − excluded = included. Output JSON with expected/observed/difference/passed per check.

Your file: `{"identified":..., "duplicates_removed":..., "automation_ineligible":..., "screened":..., "excluded_title_abstract":..., "full_text_assessed":..., "full_text_excluded":..., "included":...}`

## 2. Effect-size checks
```bash
meta-audit effects examples/effects.csv
```
CSV columns: `study,estimate,ci_low,ci_high,se,rob,grade,n_intervention,n_control` (`se` optional if CI present). Checks CI midpoint vs estimate, SE-from-CI, approximate p (normal approximation).

## 3. Heterogeneity audit
```bash
meta-audit heterogeneity examples/effects.csv
```
Reports k, fixed-effect and DerSimonian–Laird random-effects pooled estimate/CI, Q, df, I², tau². Audit check only; use your prespecified estimator (e.g. REML + Hartung–Knapp) for the manuscript.

## 4. RoB/GRADE table validation
```bash
meta-audit tables examples/effects.csv
```
Controlled vocabulary for RoB/GRADE labels and sample-size sanity checks.

## 5. Full report
```bash
meta-audit report examples/report_config.json --format markdown --out audit-report.md
meta-audit report examples/report_config.json --format json --out audit-report.json
```

## Troubleshooting
- `meta-audit: command not found`: reinstall with `python -m pip install -e .` in the active environment, or run `PYTHONPATH=src python -m meta_audit.cli --help`.
- Failed check: read `expected` vs `observed`; fix source numbers, not the audit output. Keep the report with your submission records.
- Found a bug? Open an issue with synthetic/minimal data, command, expected vs actual output, Python version.
