#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
echo "== PRISMA reconciliation =="
meta-audit prisma examples/prisma.json
echo
echo "== Heterogeneity audit (synthetic) =="
meta-audit heterogeneity examples/effects.csv
echo
echo "== Full Markdown report =="
meta-audit report examples/report_config.json --format markdown --out audit-report.md
echo "Wrote audit-report.md"
