# Tasks

## Current Focus

### Visual design pass (started 2026-12-08)

The site is almost all text. Make it more inviting, starting with the home page, **one item at a time**: build one, author reviews, then pick the next. Stay with Quarto and Bootstrap (no new frameworks); keep pages accessible (alt text, contrast, dark mode) and quick to load.

Home page candidates, in suggested order:

1. [x] **Show the first program on the home page.** (Built 2026-12-08; awaiting author review.) Hero section above "How the course works": the course title, intro, and Start Lesson 1 / Before You Begin buttons on the left; on the right, `l01_computer_report.py` in an editor-style window and its output in a terminal window with a Windows / Mac / Raspberry Pi switch ("same program, different computer, different answer"; sample output). Styles in `site/styles.css`; the page uses `pagetitle` so the old title block no longer repeats the heading. Checked at 1280 px and 390 px, light and dark, in Chromium.
2. [x] **Site identity.** (Built 2026-12-08; awaiting author review.) Author chose "terminal teal" from three mock-ups. `theme-light.scss` / `theme-dark.scss` set the accent over Cosmo and Darkly; light navbar with a teal rule; `>_` logo and SVG favicon (`site/images/logo.svg`); Open Graph and Twitter card with `site/images/social-preview.png` (made by `scripts/make_social_preview.py`). Checked home and lesson pages in light and dark mode. Slide decks not yet themed (see the last line of this list).
3. [x] **"How the course works" as cards.** (Built 2026-12-08; awaiting author review.) Author compared icon tiles, "show, don't tell", and text-only mock-ups and chose icons combined with real course material: each card has an icon, the point, and an artifact (a "What will this print?" snippet; five rows of the real spiral table, R/M/W/D across M1–M7, linking to the Scope and Sequence; the toolkit file list). Icon rules and the current set are in `site/README.md`. Checked at 1280, 1024, and 390 px, light and dark.
   - [ ] Follow-up: use the same icons wherever those ideas recur (lesson plan Predict sections, Scope and Sequence, "Code for This Lesson"), and add audience icons when the lesson table is redone (#5). Proposed: `bi-journal-text` lesson plan (for teachers), `bi-easel` slides (for the class), `bi-laptop` practice (for students). Confirm with the author before adding them to the README set.
4. [x] **Livelier getting-started cards.** (Built 2026-12-10; awaiting author review.) Author chose "icon tiles with step labels" from four mock-ups: each card has an icon tile, a STEP label over the heading, and a full-width button pinned to the bottom (solid for Start Lesson 1, outline for the others); a small lift on hover, turned off for reduced motion. New icons (`bi-tools`, `bi-calendar-week`, `bi-play-circle`) added to the README set. Checked at 1280 and 390 px, light and dark.
5. [x] **Lesson table → module panels.** (Built 2026-12-10; awaiting author review.) Author chose "compact rows inside module panels" from four mock-ups. One collapsible panel per module (`<details>`; Module 1 open with a Ready badge, Modules 2–7 Planned with hours, a one-line theme, and an overview link). Each lesson row: number tile, title, one-line hook (drafts to review), and small buttons: Lesson plan (always the full words), Slides, Practice, Quick Build; an assignment row at the end. Checked at 1280 and 390 px, light and dark; all links and anchors resolve.
   - [ ] Later: review the icons as a set (`bi-journal-text`, `bi-easel`, `bi-pencil-square`, `bi-hammer`, `bi-clipboard-check`, and the getting-started icons); they are in the README set as provisional.
   - [ ] When a module is built, move its lessons into its panel (and give it the Ready badge). #6 (course map) may be covered by these panels; decide with the author.
6. [ ] **Course map graphic.** The seven modules as a visual roadmap (or a spiral) with each module's theme and status (built / planned), linking to the overview pages and the Scope and Sequence.
7. [x] **"What a lesson looks like" tour.** (Built 2026-12-10; awaiting author review.) Author chose the tabbed tour from four mock-ups and asked for a line telling visitors to click each tab. Four pill tabs (Lesson plan, Slides, Step-through box, Practice), each a Lesson 1 screenshot beside a short explanation and a link. Screenshots come from `scripts/make_lesson_tour.py` (run after the pages change, then re-render); they stay light in dark mode. Checked at 1280 and 390 px, light and dark; all links resolve.

- [x] Module sidebars switched from `docked` to `floating` (2026-12-08) so module pages centre on wide screens like the main pages. Long inline code now wraps on phones.

- [x] Course folder page visuals (2026-12-08; awaiting author review): Windows/macOS/Linux tabs; the folder tree as a file-explorer window; naming rules as rule-then-example rows with folder/Python-file icons and ✓/✗ pairs; a "two places" backup diagram. New icons added to the README icon set.
- [x] OS tabs adopted site-wide (decision 2026-12-08): shared `group="os"` remembers the reader's choice across pages. Applied to the course folder page, Lesson 3 (system tools), and Lesson 6 (terminal steps; Windows `cd` fixed for PowerShell). Apply to every new page with OS-specific steps (Modules 2–7: `os.cpu_count()`, `shutil`, network commands, file paths).

- [x] Prediction box: lock, compare, copy (2026-12-08; awaiting author review). Change before running; Start over = new try, earlier tries kept in the copied record. Error slides (Lesson 10 Patients 1–3 and 5, Lesson 11 Round 6) use a PREDICT THE ERROR notes line. Step-through boxes need a locked-in prediction before Step; line-by-line comparison at the end (panel over the box on slides); copy button with module, lesson, slide/page, program, and link. Teacher write-up on How a Lesson Works (#prediction-box). Lesson 1 first-use teacher prompt (slides and plan) now introduces Lock in, the comparison, and the copy button; every other step-through slide (45) has a PREDICT FIRST speaker-notes line, new notes blocks added where missing (Lesson 10 Patients 1–3 and 5, Lesson 11 Rounds 1–5).
- [ ] Later: three slide step-through boxes already run past the footer once Output and Variables fill (Lesson 4 "Padding inside a box", Lesson 5 slides 1–2). Not caused by the prediction box; trim code or split the slide.
- [x] Shared slide theme (2026-12-08): `site/slides.css` and the logo on all 11 Module 1 decks; step-through boxes in teal. Optional tweaks offered: grey table-header rule, no inline-code tint.

- [x] Home page styles applied site-wide (2026-12-10; author asked for it without mock-ups, to check afterwards). Pill tabs on every tabset; Previous and Next links as buttons on every page; Module 1 overview lesson table replaced by lesson rows (same as the home page, plus the test row); every lesson plan's info box now has Slides / Practice / Quick Build / Assignment buttons (the "Slides:" text link moved there); How a Lesson Works "Who Each Piece Is For" table replaced by six audience cards; About links to the home page tour. Shared classes documented in `site/README.md`. Render clean, no broken links site-wide, coverage unchanged, no sideways scrolling; checked at 1280 and 390 px, light and dark.
  - [ ] **Author to check** (changes from 2026-12-10, nothing committed yet):
    - [ ] [Module 1 overview](site/modules/module-01-about-this-computer/index.qmd): the lesson table is now lesson rows like the home page. Check the one-line hooks (my drafts, same as the home page), the assignment row, and the new "12 · Module 1 test" row, which has no button because the test isn't on the site.
    - [ ] [How a Lesson Works](site/how-a-lesson-works.qmd): the "Who Each Piece Is For" table is now six cards. The "When" column became each card's text, `.py` files and notebooks is now titled "Python files and notebooks", and answer keys use a new icon, `bi-key` (provisional).
    - [ ] Lesson plans 1–11, the blue info box at the top: the "Slides: Lesson N slides (press S…)" text link is gone, replaced by a row of buttons (Slides, Practice, Quick Build on Lessons 3 and 5, Assignment on Lesson 11) and the note "Press S in the slides for speaker notes." Time, Expectations, overview, and Previous/Next links are unchanged.
    - [ ] Tabs now show as round pill buttons, with the open tab in a light box: the OS tabs on [Set Up Your Course Folder](site/course-folder.qmd) and Lessons 3 and 6, and the home page tour (no box there).
    - [ ] Previous and Next, at the foot of every page: the links now show as small outlined buttons; the " · " separators are hidden.
    - [ ] [About](site/about.qmd), "What a Lesson Looks Like": a new first sentence linking to the home page tour.
    - [ ] Home page tour: screenshots retaken, so the lesson plan tab now shows the new info box.
  - [ ] Not changed, possible next steps: At a Glance redesign on lesson plans; the red "For teachers" banner (still the callout's red); Before You Begin's three numbered computer options and checklist; Scope and Sequence module headings (Ready/Planned badges); planned module overviews (their planned-lesson tables feed `build_coverage.py`, so keep them as tables or update the script).

After the home page: apply what works to module overviews and lesson plans (At a Glance).

### Module 1, Lesson 3: Getting Output Right (built 2026-11-21; awaiting author review)

The seven-module plan is approved (`decisions.md`, 2026-11-21). Lesson 3 is the first lesson built to the new rules: a practical opening problem, reading first, and a Quick Build (System Banner) as its Make product.

- [x] Eight example programs (`l03_*.py`), run on Python 3; browser outputs checked with the `platform` values the web page reports
- [x] Lesson plan (75 min: Review 5, Teach 15, Predict 10, Investigate 20, Modify 10, Make 10, Check 5); real system tool (`systeminfo`, `system_profiler`, `hostnamectl`) as the opening problem; first-use teacher prompts for keyword arguments, escape characters, and syntax errors
- [x] Slides (13), with speaker notes
- [x] Practice section "After Lesson 3" on the existing Practice page (one page per lesson still deferred); new student page `quick-build-system-banner.qmd`
- [x] Answer keys: `lesson-03-answers.md`, Lesson 3 practice answers, `quick-build-system-banner-marking.md` (sample solution run)
- [x] Links: home table, Module 1 overview (Lesson 3 moved out of Planned; Lesson 4 row now "put the facts inside the banner"), sidebar, Lesson 2 Previous/Next
- [x] Notebooks rebuilt; render with no warnings; no broken links; all five steppers run in Chromium (Playwright) with expected output, including the `SyntaxError`
- [ ] Author review of Lesson 3

### Module 1, Lessons 4–5 (built 2026-11-21; awaiting author review)

- [x] Lesson 4, Better Reports with f-strings: plan, slides (14), ten example programs; padding (`:<`, `:>`, `:^`) inside the System Banner's box; names and comments (A4.2); syntax vs. run-time errors; Make is System Banner version 2 (ungraded)
- [x] Lesson 5, Values and Types: plan, slides (13), nine example programs; `str`/`int`/`float`/`bool`, `type()`, `/` gives a float, floating-point error and `:.2f`, `int()`/`float()`/`str()`, constants; Make is the Parts Receipt Quick Build (new student page `quick-build-parts-receipt.qmd`)
- [x] Practice sections for Lessons 4 and 5; answer keys (`lesson-04-answers.md`, `lesson-05-answers.md`, practice answers, `quick-build-parts-receipt-marking.md` with a run sample solution)
- [x] Links: home table, Module 1 overview (both moved out of Planned), sidebar, Previous/Next
- [x] Notebooks rebuilt; render clean; no broken links; all steppers on Lessons 4–5 and the Practice page run in Chromium with expected output (the browser runs Python 3.13)
- [ ] Author review of Lessons 4–5

### Module 1, Lesson 6 and the sample folder tool (built 2026-11-21; awaiting author review)

- [x] `site/tools/make_sample_folder.py` (published via `resources`; README in `site/tools/`): 156 files, about 7 MB, in documents, data, photos (real PNGs, dated sub-folders, 8 duplicate copies), music (WAV), projects, logs (with a zip), downloads (large filler and an empty file), old-stuff (up to 8 years old), and an empty folder. Tested: same seed gives byte-identical files and dates (also identical on Python 3.9 and 3.11); `--seed` changes it; refuses unmarked folders and files; `--reset` rebuilds only its own. `--download` still planned.
- [x] Lesson 6, Where Do My Programs Live?: plan, slides (12), seven example programs; paths, `os.getcwd()`, `os.path`; parts of the editor and its debugger (C3.1); first terminal use and first run of the sample folder tool; `FileNotFoundError`; Make starts the `toolkit` folder with `folder_check.py`
- [x] Practice section, answer keys (`lesson-06-answers.md`), links, sidebar; Scope and Sequence and Module 6 now link the tool
- [x] Render clean; no broken links; all steppers checked in Chromium
- [ ] Author review of Lesson 6; check the sample folder tool on Windows (paths, `py` launcher, OneDrive)

### Module 1, Lesson 7 (built 2026-11-21; awaiting author review)

- [x] Lesson 7, What Python Actually Runs: plan, slides (12), seven example programs; source vs. machine code, compiler vs. interpreter (C3.3, C3.4), the two error kinds as evidence that Python compiles first, live `dis` bytecode box, `platform.python_compiler()`, sorting applications / languages / operating systems (C3.5); Make is `what_runs_this.py`
- [x] Practice section, answer keys (`lesson-07-answers.md`), links, sidebar; steppers and the live `dis` box checked in Chromium
- [ ] Author review of Lesson 7

### Module 1, Lesson 8 (built 2026-11-21; awaiting author review)

- [x] Lesson 8, Inside the Computer: RAM and CPU: plan, slides (11), five example programs; component tour (C1.1) and a program's journey from drive to RAM to CPU; labelling lines RAM / CPU / screen (C1.4); `sys.getsizeof` (64-bit vs. the browser's 32-bit sizes) and `id()`; upgrade scenarios; Make annotates the Parts Receipt
- [x] Practice section, answer keys (`lesson-08-answers.md`), links, sidebar; steppers checked in Chromium
- [ ] Author review of Lesson 8

### Module 1, Lesson 9 (built 2026-11-21; awaiting author review)

- [x] Stepper: new `input="Sam|8"` option answers `input()` prompts from a preset list, shows each answer as if typed, and notes the answers under the code (`site/README.md` updated). Retested all 50 steppers on Lessons 1–9 and the Practice page after a first version broke them (a `\n` inside the JavaScript template string).
- [x] Lesson 9, Talking Back, and a First Look Ahead: plan, slides (11), eight example programs; `input()` and input-processing-output (A2.1); `input()` gives strings (88 GB again); reading `if`/`elif`/`else` on three operating systems and a `for` loop (A2.2); `IndentationError` in the practice; Make is `welcome.py`
- [x] Practice section, answer keys (`lesson-09-answers.md`), links, sidebar
- [ ] Author review of Lesson 9

### Module 1, Lesson 10 (built 2026-11-21; awaiting author review)

- [x] Lesson 10, Error Clinic: plan, slides (14), eleven example programs; reading a traceback bottom up, finding your own line in a traceback through Python's files, the three kinds of error side by side, the six-step debugging routine, five "patients", bug swap, `error_guide.txt` for the toolkit. A4.1 added to Module 1's expectations (overview, Scope and Sequence summary and coverage table).
- [x] Stepper now reports `IndentationError` by name (it showed every syntax-type error as `SyntaxError`).
- [x] Practice section, answer keys (`lesson-10-answers.md`), links, sidebar; steppers checked in Chromium
- [ ] Author review of Lesson 10

### Module 1 complete: Lesson 11, the test, and the full assignment (2026-11-21; awaiting author review)

- [x] Assignment now covers all of Module 1: Part A2 (reading a program with `input()` and f-string padding), Part B upgraded (`input()` greeting, lined-up f-strings, one converted-and-calculated value), Part C notes that `input()` must be replaced for the browser box (quarto-live gives `[Errno 29] I/O error`), new Part D (drive, RAM, CPU, interpreter; compiled vs. interpreted). Starter file, rubric, marking notes, and overview text updated.
- [x] Lesson 11, Review and Assignment Work Period: predict-off review game (six programs, lightning round), test check-in table, 40-minute work period with a hand-in checklist; slides; review answers
- [x] Module 1 test (60 marks, three parts) and answers in `answer-keys/`, every code answer produced by running it; listed on the overview without a link
- [x] Module 1 overview: all lessons listed, Planned section removed; Scope and Sequence Module 1 summary updated (input taught, `os` in Lesson 6)
- [x] Render clean; no broken links; 57/57 expectations; no site links to `answer-keys`; all steppers checked in Chromium
- [ ] Author review of Lesson 11, the assignment changes, and the test
- [ ] Decide: split the Practice page into one page per lesson (it now has ten sections), and group the Module 1 sidebar by lesson instead of by audience (22 links)

### Expectation coverage chart (built 2026-12-08; awaiting author review)

- [x] `scripts/build_coverage.py` reads the official expectations, the module overviews (planned codes and planned-lesson tables), and lesson plan tags, and writes the new **Expectation Coverage** page (`site/expectation-coverage.qmd`: 57 rows by strand, one column per module plus World, built lessons linked, planned lessons in grey) The Scope and Sequence's Expectation Coverage section is now a paragraph introducing that page (author's choice: one comprehensive table, not two); the hand-typed table it replaced matched the overviews exactly.
- [x] Short plain-language labels for all 57 expectations: `references/official-curriculum/ics3u-expectation-summaries.md` (author to review wording).
- [x] Linked from Getting Started → Expectation Coverage; current status: 15 of 57 taught in built lessons, 57 of 57 planned, no mismatches.
- [ ] Tag the Module 1 assignment, Quick Builds, practice page, and test with expectation codes (AGENTS.md asks for it; they have none yet), then add an "assessed in" column to the chart.

### Next

1. Sample folder tool: add `--download` (files hosted on the site, licence-checked, falling back to local generation) before Module 5 Lesson 7 reads its download code.
2. Quizzes for Lessons 1–2, in `answer-keys/module-01-about-this-computer/` (public in the repo, off the site).
3. Documents for written work: Word (`.docx`) and fillable PDF versions of longer written parts. Recommendation: Quarto's `docx` output from the same source (uploads to Drive convert to Google Docs); fillable PDFs only for fixed forms such as the test plan table. Decide before Module 2's assignment.
4. Confirm the Colab values in Lesson 1's teacher notes by running the program in Colab (needs the author's account).
5. After the next push, test the notebook Open in Callysto | Colab links.
6. As modules are built: remove "(planned)" labels and Draft callouts; give each module a sidebar like Module 1's; check network lessons against school IT constraints.

### Later

- From the audits: screen-reader duplication in line-highlight fragments; skip link; wide tables on phones (rubric, Scope and Sequence; a 2026-12-08 scan at 390 px also found sideways scrolling on the assignment, both Quick Builds, and Lessons 2, 4, 6, 7, 10 from tables, long code lines, and heading anchor icons); expectation-code glosses; one practice page per lesson (decide when Lesson 3's practice is added); dark-mode check of steppers and live editors; cycle diagram at 390 px.
- Lesson plans name the `answer-keys` folder in plain text (no link). Confirm that's wanted.

## Open Questions

- **Parked (2026-11-21, author away for a week): generic name, ICS3U as the main alignment.** Before announcing the site, consider renaming it so the URL isn't tied to ICS3U ("design to one, map to many"): ICS3U stays the backbone (hours, pacing, assessment, Strand D) and its codes stay on the pages; other curricula get alignment pages built from compliance audits (first: TEJ4M, once the author has the curriculum PDF; later other provinces and states). Steps: (1) author picks a name and URL slug; (2) rename the repo, update about 30 files with repo or URL references (site config, feedback script, notebook Colab/Callysto links, READMEs), add redirect pages for old `/ics3u/` links, retitle the site, record the decision; (3) TEJ4M audit and alignment page; (4) then send the ACSE email. Ontario-specific details (HST, electricity rates, Computers for Schools; about 11 places) need only "use your local rate" notes.
- **ACSE reviewer email** (`acse-review-request-email.md`, draft, not committed): on hold until the naming question is settled. Update the URL, the lesson count, and the TEJ4M angle before sending; the draft is git-ignored (author's change).

- **Idea to consider (2026-11-18): two tracks.** Track 1 (current plan) builds computer-related utilities. Track 2 would teach the same ideas through creating media and art, the way Turing graphics did for Ontario beginners. Notes for discussion:
  - Standard-library options: `turtle` (closest to Turing's drawing commands), `tkinter` Canvas (shapes, animation, simple games), writing SVG files as plain text (they open and edit in Inkscape), and generating sound with the `wave` module. Third-party options as extensions: Pillow (images), pygame-ce (games and animation), py5 (Processing-style).
  - Fits the curriculum well: pixels, colour codes, and image and sound file sizes cover A1.2 (data representation); graphics cards and monitors connect to C1.
  - MCP: the official Python MCP SDK makes small MCP servers possible, but MCP connects an AI assistant to an app, so it suits a Module 7 project or extension more than core lessons. For students' own code to control an app directly, the app's scripting interface (e.g., Inkscape's command line and Python extensions) is simpler. Candidate apps: the ArtCraft suite (e.g., PhotoCraft, a Photoshop alternative, and an Illustrator alternative) and Affinity; check which have MCP servers or scripting interfaces.
  - Cost: two full tracks doubles the materials. A lighter version keeps shared lessons and skills, and gives each module a Track 1 and a Track 2 anchor program and assignment.
  - Parked for now because of the extra work. If pursued, it may live in a separate GitHub repository rather than this one.

- (Resolved 2026-11-21: Module 5, On the Network.) Networking projects: the author wants programming projects about computer networks (e.g., programs that report the computer's address and name). Decide whether and where they fit in the scope and sequence. Resources:
  - [netsim](https://cs.uwaterloo.ca/~m2mazmud/netsim/) (University of Waterloo): a browser game about how packets move across the Internet. Suggested on the ACSE list (2026-11-16) for Grade 10s.
  - [errorinn/netsim](https://github.com/errorinn/netsim): its source code, MIT licensed, written in PHP, last updated 2020. A school can host its own copy. The public site slows down when a whole class registers at once, which could also be a teaching point about server load.

- How worksheets reach Google Docs: see the Documents task above (Word and fillable PDF, 2026-11-18).
- Whether the GitHub account has Pro (needed for Pages from a private repository; free for verified teachers through GitHub Education).
- This Mac has a global Jupyter kernel pointing to a missing environment (`/Volumes/Extreme-SSD/.../.venv`). Lesson pages avoid it with `engine: markdown`, but it may affect other Quarto projects.

## Recently Completed

- 2026-11-21: Author approved the seven-module plan (all five open points).
- 2026-11-19: Round 2 audit fixes (`audits/audit-response_2.md`): assignment file names, Lesson 2 Make time, Make filenames on slides, Quick Builds as lesson Make products, a work period in Modules 1–6 (five lesson merges), World on-ramps, Previous/Next on every page, open-computers lead line, Module 1 sidebar replacing the Module 1 menu.
- 2026-11-18: Planned overview pages for all seven modules and Computer Science in the World; Scope and Sequence for seven modules; Skill Builders, Quick Builds, toolkit thread; open-computers messaging; private feedback link in the margin; tracing notebooks and `.py` comments for answers; course folder page and Handing In Work section.
- 2026-11-16: Round 1 audit fixes (`audits/audit-response.md`): Lesson 1 Compare and Make slides, Lesson 2 variable-change stepper, slide footers, speaker notes, trace-table rule, practice and assignment layout, Previous/Next on lesson pages; `private/` renamed `answer-keys/` and tracked.

- 2026-11-16: Research references (About page and `teaching-approach.md`) expanded to full APA 7 with DOI links, after Grok's reference audit (`audits/references-audit.md`); all details confirmed against Crossref. In-text citations for three or more authors now use "et al.".

- 2026-11-15: Overviews, practice, and assignments. New How a Lesson Works page (who each piece is for; before, during, and after class; cycle diagram). Lesson plans now open with a "For teachers" banner and At a Glance summary, and gain an After the Lesson section. New Module 1 overview, student Practice page (Lessons 1–2, reading first, interactive, code tables without exit tickets), and draft Module 1 Assignment (Computer Report Card) with rubric. Slides end with an "After class" slide. Getting Started and Module 1 menus reorganized by audience. Private answer keys for practice and the assignment. New example programs run and verified.

- 2026-11-15: Lessons now end with "Code for This Lesson" (`.py` downloads, notebooks, Open in Callysto | Colab, via `{{< lesson-code >}}`) and "Feedback" (`{{< feedback >}}`) sections; added a Buy Me a Coffee link (top right); Ontario Computers for Schools link and a "Who This Course Is For" section on About.

- 2026-11-15: Repo published at github.com/pbeens/ics3u. Found `private/` (answer keys) had been pushed; added it to `.gitignore` and untracked it locally (history rewrite pending author approval). Added MIT LICENSE; feedback issue form plus per-page "Report an error or suggest a change" links prefilled with page title and URL (verified in headless Chrome on all pages); Open in Callysto | Colab links in every notebook. Slimmed the home page to quick-start cards and a lesson table; moved philosophy, research, feedback, and license to a new About page. Added a VS Code and agentic programming section to Before You Begin.

- 2026-11-15: Added `notebooks/`: every example program mirrored as a read-first Jupyter notebook (`MM-LL-name.ipynb`), generated by `scripts/build_notebooks.py`. All 7 Module 1 notebooks validated with nbformat and their code run.

- 2026-11-15: Added the Before You Begin page (teacher setup): a local Python demonstration computer; student computers in order of preference (real computers, refurbished, Raspberry Pi); Colab and Callysto Hub as backups, with why online Python reports a different machine; pre-Lesson 1 checklist. Linked from the navbar, home page, and Lesson 1 teacher notes.

- 2026-11-14: Built the predict-and-step box (`stepper` shortcode) and replaced Python Tutor and the separate Predict/Run sections in Lessons 1–2 with it; it runs the real programs, including `platform`. Added teacher prompts (step-through colours, Variables panel, reading an error) on lesson pages and in slide notes. Fixed the hidden source showing on slides and widened the code panel. All steppers verified in headless Chrome on pages and slides.

- 2026-11-14: Rebuilt Lesson 1 around `platform` only (one line → labelled report → where code runs: classroom, browser, Colab) and added Lesson 2, Exploring the platform Library (`dir()`, documentation, variables, Python Tutor trace, reading errors). New tested examples, slides, and private answer keys for both; every code cell verified in headless Chrome. Moved `os` and `shutil` to Module 2 in the scope and sequence.

- 2026-11-14: Built Module 1, Lesson 1 (lesson page, Reveal.js slides, tested example programs, private answer key). Installed quarto-live for runnable Python and added a `pytutor` shortcode for Python Tutor (Python 3.11). Verified both in headless Chrome: code cells run and print correct output; Python Tutor loads the example. Added a Module 1 menu to the site.
- 2026-11-14: Rewrote the scope and sequence as a spiral of six themed modules plus Computer Science in the World; added a spiral table (read, modify, write, design); coverage of all 57 expectations and 110 hours verified by script.
- 2026-11-14: Drafted the first scope and sequence, removed the unreliable `sections/` extraction, and switched the site build to render into `site/_site/` and mirror into `docs/`.
- 2026-11-14: Created `ics3u-expectations.md` (14 overall, 57 specific expectations), checked against PDF pages 39–46.
- 2026-11-14: Project initialized; curriculum PDF copied into `references/official-curriculum/`; teaching approach documented.
