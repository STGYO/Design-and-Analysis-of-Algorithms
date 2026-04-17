# Website

This folder contains the generated study website powered by MkDocs.

## Local setup

1. Install dependencies:
   - `python -m pip install -r website/requirements.txt`
2. Generate website pages from repository content:
   - `python website/scripts/generate_docs.py`
3. Preview locally:
   - `python -m mkdocs serve -f website/mkdocs.yml`

## Build static site

- `python -m mkdocs build --clean -f website/mkdocs.yml`

The generated static site is written to `website/site/`.

## Make targets

You can use the root Makefile shortcuts:

- `make website-install`
- `make website-generate`
- `make website-serve`
- `make website-build`
- `make website-deploy`
- `make website-clean`
