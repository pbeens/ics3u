# Scripts

Shared project utilities.

- `build_notebooks.py` — mirrors every lesson example program (`site/modules/*/examples/*.py`) as a Jupyter notebook in `notebooks/`. Run it after adding or changing an example program.
- `build_coverage.py` — builds `site/expectation-coverage.qmd`, the compliance chart, from the expectation tags on lesson plans and module overviews, and prints any mismatches. Run it after changing expectation tags.
- `make_social_preview.py` — screenshots the home page hero from `docs/` into `site/images/social-preview.png`, the image shown when a link to the site is shared. Run it (then re-render) after the hero changes. Needs Playwright with Chromium.
- `make_lesson_tour.py` — screenshots Lesson 1 from `docs/` (lesson plan, a slide and the lesson page with a locked-in step-through box, the practice page) into `site/images/lesson-tour/`, for the home page's "What a lesson looks like" tabs. Run it (then re-render) when those pages change. Needs Playwright with Chromium, Pillow, and a network connection (the step-through boxes load Pyodide).
