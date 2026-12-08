# Scripts

Shared project utilities.

- `build_notebooks.py` — mirrors every lesson example program (`site/modules/*/examples/*.py`) as a Jupyter notebook in `notebooks/`. Run it after adding or changing an example program.
- `build_coverage.py` — builds `site/expectation-coverage.qmd`, the compliance chart, from the expectation tags on lesson plans and module overviews, and prints any mismatches. Run it after changing expectation tags.
- `make_social_preview.py` — screenshots the home page hero from `docs/` into `site/images/social-preview.png`, the image shown when a link to the site is shared. Run it (then re-render) after the hero changes. Needs Playwright with Chromium.
