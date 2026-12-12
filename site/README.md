# Site

Quarto source for the public ICS3U teacher website. Everything here is published.

- `_quarto.yml` — site settings and navigation. The navbar stays Home · Getting Started · Modules · About; each built module gets its own left sidebar (overview, For teachers, For the class, For students) under `website.sidebar`, shown only on that module's pages, with `style: floating` so the page stays centred on wide screens. Every page ends with a `## Previous and Next {.unlisted}` section.
- `index.qmd` — home page: quick start and lesson list.
- `how-a-lesson-works.qmd` — for teachers: who each piece is for, and the before / during / after class cycle.
- `about.qmd` — course philosophy, lesson structure, research, feedback, and license.
- `_extensions/lesson-tools/` — `{{< lesson-code >}}` (code downloads and notebook links) and `{{< feedback >}}` (Feedback section) shortcodes for lesson pages.
- `_feedback.html` — adds "Report an error or suggest a change" links that open the GitHub feedback form with the page filled in.
- `before-you-begin.qmd` — teacher setup: a local Python computer for demonstrations and for students, with online options as backups.
- `scope-and-sequence.qmd` — modules, hours, the spiral table, expectation coverage, and assessment overview.
- `modules/` — one folder per module: `index.qmd` (overview, for teachers), lesson plans (for teachers), slide decks (for the class), `practice.qmd` and `assignment.qmd` (for students), and `examples/` (program files; `lLL_*.py` per lesson, `mMM_*.py` for module assignments).
- `_extensions/r-wasm/live/` — the [quarto-live](https://github.com/r-wasm/quarto-live) extension: runnable Python in the browser (Pyodide). Installed with `quarto add r-wasm/quarto-live`.
- `_extensions/stepper/` — project shortcode for the predict-and-step box: prediction box, line-by-line stepping, output, and variables, running in the browser (Pyodide).
- `_extensions/pytutor/` — project shortcode that embeds a Python file in a [Python Tutor](https://pythontutor.com) visualizer (only for programs that use modules Python Tutor allows).
- `_scripts/sync_docs.py` — copies the build into `../docs/` after each render.
- `.nojekyll` — copied into `docs/` on every build so GitHub Pages serves Quarto's output as-is.

## Build

From the project root:

```sh
quarto preview site   # live preview
quarto render site    # build, then copy into ../docs/
```

Quarto builds into `_site/` (ignored by Git). After each render, `_scripts/sync_docs.py` replaces `../docs/` with an exact copy of `_site/`, so stale pages never linger on the published site.

## Lesson Files

Each lesson in `modules/module-NN-name/` has:

- `lesson-NN-name.qmd` — the lesson page (`format: live-html`).
- `lesson-NN-name-slides.qmd` — the slide deck (`format: live-revealjs`, `theme: default`, `css: ../../slides.css` for the shared teal look, `logo: ../../images/logo.svg`, `center: false` (content stays at the top), `include-after-body: ../../slides-fit.html` (the "Fit to screen" button on tall slides), `toc: false`, `history: false` so slide changes do not fill the browser history and one Back click returns to the site).
- `examples/*.py` — every example program, run and tested before publishing. Step-through boxes and Python Tutor embeds read these files directly. File names are `lLL_name.py` (lesson number first); `scripts/build_notebooks.py` mirrors each one into `../notebooks/`.

Answer keys for each lesson go in `../answer-keys/module-NN-name/`.

## Interactive Code

- **Runnable code:** a code block marked `{pyodide}` becomes an editor with a **Run Code** button. Python runs in the browser, in a small virtual computer (it reports `Emscripten`, `wasm32`, one core). The first run downloads about 10 MB.
- **Predict and step:** `{{< stepper file="examples/l01_computer_report.py" >}}` shows the file with a prediction box and Step / Back / Run all / Start over buttons. Step and Run all unlock only after **Lock in prediction** (**Change** reopens it until the run starts; **Start over** begins a new try, and earlier tries go into the copied record); when the run ends, the box compares prediction and output line by line (a panel over the box on slides, inline below it on pages) and offers **Copy my prediction and the result**, which adds the module, lesson, slide or page heading, program file, and link, read from the page URL and headings. On slides, every step-through slide's speaker notes start with the standard PREDICT FIRST line (students write in their tracing notebooks; the teacher locks in the class's most common answer, then steps); copy it from any Module 1 deck. Python runs in the browser, so `platform` and other standard modules work. Colours: yellow with an arrow = next line, green = just ran, red = stopped with an error. For programs that use `input()`, add `input="Sam|8"`: the box answers each prompt in turn and shows the answer as if typed.
- **Python Tutor:** `{{< pytutor file="examples/....py" height="500" >}}` embeds a file in Python Tutor (Python 3.11). It needs internet access, runs code on Python Tutor's server, and rejects many modules (including `platform`, `os`, and `shutil`).
- **Teacher prompts:** on lesson pages use `::: {.callout-tip title="Teacher prompt"}`; on slides put the prompt in speaker notes. See [../project-docs/teaching-approach.md](../project-docs/teaching-approach.md).
- Pages and decks that use `{pyodide}` blocks must set `engine: markdown` so Quarto does not try to run them with Jupyter at build time.

## Rules

- Only `.qmd` files are rendered, so README files like this one are not published.
- Never put answer keys, marking notes, or teacher-only notes here; they go in `../answer-keys/`, and the site never links to them.
- Lessons follow [../project-docs/teaching-approach.md](../project-docs/teaching-approach.md): reading code comes before writing code.
- Use lowercase kebab-case names, e.g. `modules/module-01-about-this-computer/lesson-01-ask-the-computer.qmd`.
- Links that leave the site always open in a new tab, with a small external-link icon (`link-external-newwindow` and `link-external-icon` in `_quarto.yml`). Write external links as normal Markdown links; no extra markup is needed.
- Look and feel: the accent colour is "terminal teal" (`#0f766e` light, `#2dd4bf` dark), set in `theme-light.scss` and `theme-dark.scss` on top of Cosmo and Darkly; the navbar stays light (dark in dark mode) with a teal rule. The logo, favicon, and social preview image are in `images/`. Page-level styles (such as the home page hero) are in `styles.css`.
- Shared page styles (all in `styles.css`; reuse them rather than inventing new ones):
  - **Icon cards** (`.icon-card` in a `.grid .icon-card-grid`): an icon tile, a small uppercase label (STEP 1, FOR TEACHERS), a heading, text, and an optional full-width `.card-btn`. Cards lift on hover only when they have a button. Used on the home page (getting started) and How a Lesson Works (who each piece is for).
  - **Lesson rows** (`.lesson-list` of `.lesson-row`): number tile, title, one-line hook, and small audience-icon buttons (Lesson plan, never "Plan"; Slides; Practice; Quick Build as `.btn-soft`). Wrapped in a `<details class="mod-panel">` per module on the home page; bare on module overviews.
  - **Info buttons** (`.info-buttons`): the same buttons in each lesson plan's info box.
  - **Tabs:** every `panel-tabset` shows pill tabs; the open tab's content sits in a light box (the home page tour has none).
  - **Previous and Next:** the links in every page's `## Previous and Next {.unlisted}` section show as small buttons, by CSS alone; keep writing them as links separated by " · ".
- Icons: use [Bootstrap Icons](https://icons.getbootstrap.com/) (bundled with Quarto) as `<i class="bi bi-NAME" aria-hidden="true"></i>`, always next to visible text, never alone. An icon is a signpost, not decoration: each idea has one icon, used the same way on every page, and no other idea uses it. Current set: `bi-book` reading and predicting code; `bi-arrow-repeat` the spiral; `bi-terminal` real programs and running code; `bi-windows`, `bi-apple`, `bi-ubuntu` operating-system tabs; `bi-folder-fill` and `bi-filetype-py` folders and Python files in folder views and naming examples; `bi-check-lg` / `bi-x-lg` do and don't examples; `bi-laptop` and `bi-usb-drive` where files are stored (the computer, a USB key or cloud drive). On the home page getting-started cards: `bi-tools` setting up, `bi-calendar-week` the lesson routine, `bi-play-circle` starting to teach. In the home page lesson list (provisional, to be reviewed): `bi-journal-text` lesson plan (always labelled "Lesson plan", never "Plan"), `bi-easel` slides, `bi-pencil-square` practice, `bi-hammer` Quick Build, `bi-clipboard-check` module assignment. Also provisional: `bi-key` answer keys and marking notes (How a Lesson Works). Add new ideas to this list before using them.
- Operating systems: when instructions differ by operating system (paths, menus, terminal commands), put them in tabs: `::: {.panel-tabset group="os"}` with tabs headed `## <i class="bi bi-windows" aria-hidden="true"></i> Windows`, `## <i class="bi bi-apple" aria-hidden="true"></i> macOS`, and `## <i class="bi bi-ubuntu" aria-hidden="true"></i> Linux or Raspberry Pi`, in that order. The shared `group="os"` makes every tab set on the site follow the reader's last choice. Keep steps that are the same on every system outside the tabs. Use a table instead only when comparing the systems is the point (for example, Lesson 1's CPU type table). Slides keep short inline notes, such as "(Windows: `py`)".
- Shared theme options live at the top level of `_quarto.yml` so they apply to both `html` and `live-html` pages; slide decks override `theme` and `toc` in their own front matter.
