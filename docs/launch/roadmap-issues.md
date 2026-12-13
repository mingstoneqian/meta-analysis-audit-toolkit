# Roadmap

These items are tracked as GitHub issues. The PyPI item was completed in v0.1.1.

## 1. Failing-check examples + exit codes
Labels: enhancement, good first issue
Body: Add `examples/prisma_failing.json` and document expected vs observed output. CLI should exit non-zero when any check fails so it can run in CI/manuscript build pipelines. Acceptance: failing example, exit code test, README section.

## 2. PRISMA 2020 checklist mapping
Labels: enhancement, documentation
Body: Map audit checks to PRISMA 2020 items (flow counts, synthesis results, certainty). Output a checklist table in the report with item, status, source field. Not a substitute for completing the checklist.

## 3. Covidence / RevMan CSV templates
Labels: enhancement
Body: Provide import templates matching common Covidence extraction and RevMan data exports; column-mapping config so users do not rename columns by hand. Synthetic example files + tests.

## 4. Forest-plot data check
Labels: enhancement
Body: Compare figure data CSV (study, estimate, CI, weight) against effects CSV; flag mismatched estimates/CIs/weights and ordering differences.

## 5. Estimator options: REML + Hartung–Knapp
Labels: enhancement, statistics
Body: Add REML tau² and Hartung–Knapp CI as audit options alongside DL, with references and tests against published examples. Default remains clearly labelled audit check.

## 6. Ratio measures (OR/RR/HR) log-scale checks
Labels: enhancement, statistics
Body: Support log-scale CI midpoint/SE checks for ratio measures; input flag `measure: ratio|difference`; tests with synthetic OR data.

## 7. Docs site + worked example
Labels: documentation
Body: MkDocs/GitHub Pages site: quickstart, input formats, worked synthetic review end-to-end, methods note on limits, FAQ.

## 8. PyPI release + Trusted Publishing
Labels: release
Body: Publish `meta-analysis-audit-toolkit` to PyPI via Trusted Publishing (see docs/launch/pypi-zenodo.md), add install badge, test `pip install` in clean venv.

## 9. Zenodo DOI for releases
Labels: release, documentation
Body: Enable Zenodo GitHub integration before next release; add DOI badge + CITATION.cff DOI; verify record metadata (author ORCID, license MIT).

## 10. Accessibility + report polish
Labels: documentation, good first issue
Body: Report tables instead of raw JSON blocks, plain-language pass/fail summary at top, colour-free status labels (PASS/FAIL text).
