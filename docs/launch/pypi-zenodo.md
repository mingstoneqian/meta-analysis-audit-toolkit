# Packaging and archival notes

## PyPI

The package is published on PyPI as `meta-analysis-audit-toolkit` using GitHub Trusted Publishing. The workflow is `.github/workflows/publish.yml`, uses the `pypi` environment, and runs when a GitHub release is published. No long-lived PyPI token is stored in the repository.

Install:

```bash
python -m pip install meta-analysis-audit-toolkit
meta-audit --help
```

## Zenodo DOI

Zenodo archival is not yet enabled. Before a future release intended for archival:

1. Link the GitHub repository in Zenodo.
2. Enable `mingstoneqian/meta-analysis-audit-toolkit` before publishing that release.
3. Validate `CITATION.cff` metadata.
4. Publish the GitHub release and verify the Zenodo record and DOI.
5. Add the DOI to the README and `CITATION.cff`.
