# Tasks

## Current Focus

### Outstanding: everything open as of 2026-12-11 (all of Modules 1–7 built; nothing committed since the Module 6 snapshot)

Detail for each item is in the module sections below. Tick items here as you finish them.

**Housekeeping (before you push)**
- [x] Module 7 and Modules 1–6 are committed (d1cff6e). The audit fixes below (2026-12-11 night) are **uncommitted** for you to review; ask for a commit message when ready.
- [ ] A `quarto preview site` process (started by you) is still running. Stop it before committing, so it can't write temp files into `site/` or half-rebuild `docs/`.
- [ ] After the push: test the notebook Open in Callysto | Colab links (Next item 5).

**Decisions only you can make**
- [ ] Module 7: how to use the 2–3 spare periods (project time or a second presentation period).
- [ ] Module 7: Google Docs or Word versions of the project templates (Next item 3).
- [ ] Module 7 / course: do you want a final-exam outline (code reading and tracing)? None exists.
- [ ] Module 6: `lab-power-readings.csv` holds screen-time minutes, not watts. Fix the generator or rename the file?
- [ ] Next item 8: test-file pack. Recommendation: add small valid PDF and JPEG files to `make_sample_folder.py`.
- [ ] Naming and URL question (Open Questions, parked 2026-11-21), which holds up the ACSE email.
- [ ] Lesson plans name the `answer-keys` folder in plain text. Confirm that is wanted.

**Review queue** (each module section lists its own links; look hardest at the flagged lessons)
- [ ] Module 7: lessons 1–11, project, templates, Skill Builder, answer keys.
- [ ] Module 6: lessons 2–11, practice, Quick Builds, assignment, test and keys.
- [ ] Module 5, Module 4, Module 3, Module 2, and Module 1 sections below: each still has unticked author-review items.
- [ ] Visual design pass: the "Author to check" list under it, plus the optional slide-theme tweaks.
- [ ] Expectation summaries wording (`references/official-curriculum/ics3u-expectation-summaries.md`).

**Not verified (needs a real computer or your account)**
- [ ] Slides: all 75 decks now top-align (`center: false`) and show a "Fit to screen" button (`site/slides-fit.html`) on slides taller than the slide area. Tested on Module 6 Lesson 8 slide 6 in Chromium only; try it in your browser and on a projector. Tall slides still overlap the footer until fitted.
- [ ] Module 5 and Module 7: the real network and speed checks (they ran only as sample output or on CPython, not in a browser).
- [x] Module 6: the runnable `{pyodide}` Modify cells. Headless Chromium on `practice.html` shows 30 Run buttons, 10 editors, and no page errors, the same pattern as Module 1's practice page (28 buttons, 10 editors). I did not click Run in each cell; do one spot check in your own browser.
- [ ] Module 6 Lesson 1 Program B: browser says `[Errno 44]` where a real computer says `[Errno 2]`; plan notes it.
- [ ] Colab values in Lesson 1's teacher notes (Next item 4).

**Build work still on the list**
- [ ] Next items 1, 2, 3, 6, 7, 9: sample folder `--download`; quizzes for Lessons 1–2; Word/PDF versions of written work; remove leftover "(planned)" labels; dress up pages with graphics; the other-jurisdictions page.
- [ ] Visual design: item 6 (course map graphic), the icon-set follow-ups under #3 and #5, and the Module 1 overview's "possible next steps".
- [ ] Tag the Module 1 assignment, Quick Builds, practice, and test with expectation codes; add the "assessed in" column.
- [ ] Split the Practice page into one page per lesson (decide when Lesson 3's practice is added).
- [ ] "Later" items: accessibility audit fixes, three slide step-through boxes that overflow the footer, sideways scrolling on phones.

### Audit follow-up (Grok `audit.md`, Antigravity `audit_agy.md`, Grok `audit_agy_response.md`; worked overnight 2026-12-11)

Run from `audit_agy.md` §5; where the files disagree, `audit_agy.md` wins (Grok agreed). All Tier 1 items are done, rendered (`quarto render site`, no preview was running), and `build_coverage.py` re-run. No `.py` example changed, so `build_notebooks.py` was not needed. **Nothing is committed.**

**Done (Tier 1)**
- [x] Module 7: all 11 lesson-plan banners no longer mention a practice page (Lessons 1–3 say the project templates start in Lesson 4).
- [x] Skill Builder: *From Module* labels fixed on items 1–5 (and in `answer-keys/module-07-software-project/skill-builder-answers.md`); Item 4 heading no longer promises a function without `return` (kept `sb_04.py`); YAML expectations corrected (dropped C2.1; added A1.5, A1.6, A3.2, A4.4); Item 12 warns a program may stop with an error.
- [x] Module 2 Lesson 8: Make is 15 min, so the plan sums to 75. All 75 plans now sum to 75.
- [x] Task-list leaks removed (Module 7 overview, Module 5 Lesson 7).
- [x] World ordering: on Modules 2–6 overviews, **Next** is now the World lesson and **Then** is the next module; the World overview says "under **Next**".
- [x] Module 7 overview Previous/Next now has the Lesson 1 plan.
- [x] Scope and Sequence: Draft callout removed; M5 (+A4.1, A4.4) and M6 (+A3.1, A4.1) expectation lists aligned; toolkit-import claims, Module 5 log claim, `--download` claim, Module 4 benchmark reuse (here and on Module 3's overview), "planned lessons", and the coverage paragraph corrected.
- [x] Skill Builder / quiz wording made honest (see decision 1 below for the part that is yours): Scope and Sequence Practising the Basics and Assessment Overview, the six overview "Until the Skill Builder is ready" lines (now point to Practice and to the Module 7 Skill Builder), Module 1 `(Planned)` moved off the whole Practising the Basics heading onto the Skill Builder bullet.
- [x] About ("being written", `platform`-only note, "Runnable code in the lessons"), Home (practice page claim, trailing "seven modules" line), Before You Begin (Module 6 read-only wording), `scripts/build_coverage.py` boilerplate, and the regenerated Expectation Coverage page.
- [x] Staged assignment dates on the Module 1 and Module 2 overviews now match their assignment pages.
- [x] Small traps: Module 4 assignment notes the 5→6 score change; Module 5 Practice Lessons 8 and 9 say the Make is the retrieval; Module 6 Lesson 1 USB note names the `home =` line.
- [x] Chromium check of Module 6 Run buttons (above).

**Questions for you (morning)**
1. **Quizzes and per-module Skill Builders:** I marked them *planned* (the reversible option) on Scope and Sequence, overviews, and Module 1. About and README still say "quizzes" and "worksheets" as if they ship; `how-a-lesson-works.qmd` mentions "quiz answers". Keep promising them, or retire them in favour of Practice + Quick Builds + the Module 7 Skill Builder? I'll make the wording match your answer.
2. **☕ Buy me a coffee:** keep in the navbar, or move to the footer/About?
3. **Home hero "Start Lesson 1":** keep opening the lesson plan, add a Slides button, or switch to slides?
4. **Spiral table:** change Module 1 Input and Arithmetic (and Module 3 Writing functions) from M to W? These go together, and the home mini-table (`site/index.qmd`) must match.
5. **A4.2 tags:** retag lessons in Modules 2–6 that require names, comments, and indentation, or keep A4.2 only where conventions are explicitly taught?
6. **`lab-power-readings.csv`** (holds screen-time minutes): rename it or generate real wattage rows? (Same as the open item above.)
7. **Visual/textbook polish** (Grok's "Pages to spruce"): which single item first? Candidates: course map; project-templates ` ```text ` blocks (5 of 8) as real tables; Practice mini-nav; World as an eighth home panel; a chapter opener for the World page. I did none, per the one-at-a-time rule.
8. **Computer Science in the World:** build it now? It is the biggest remaining gap (D2.2, D2.3, D3.1–D3.5; six hours). I did not start it because it is new content, not cleanup. Suggested first lesson: *Who Builds Computers?*
9. **Module 2 assignment pacing:** its page says Part C comes "after Lesson 8, once Part B runs," but Part B is "after Lesson 9". Should Part C move to after Lesson 9, or Part B's first draft to Lesson 8? (I only synced the overview to the assignment as written.)
10. **Module 6 `answer-keys/.../list_folder.py`** uses `part = "downloads"`, while the site programs use `folder =`. Harmless; align it?
11. **Spelling:** `licence` (noun) vs `license` and `analyze` vs `analyse` are mixed. Canadian Oxford accepts both `-ize` forms; leave as is?
12. **Rest of Tier 2/3:** Module 7 spare periods, final-exam outline, Word/PDF templates, and `--download` are unchanged and still yours to decide.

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
  - [ ] **Author to check** (Module 1 and site-wide changes, 2026-12-08 to 12-10). Links go to the published site; before you push, run `quarto preview site` and open the same path.
    - [ ] [Module 1 overview](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/index.html): the lesson table is now lesson rows like the home page. Check the one-line hooks (my drafts, same as the home page), the assignment row, and the new "12 · Module 1 test" row, which has no button because the test isn't on the site.
    - [ ] [How a Lesson Works](https://peter.beens.ca/ics3u/how-a-lesson-works.html#who-each-piece-is-for): the "Who Each Piece Is For" table is now six cards. The "When" column became each card's text, `.py` files and notebooks is now titled "Python files and notebooks", and answer keys use a new icon, `bi-key` (provisional).
    - [ ] Module 1 lesson plans ([1](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-01-ask-the-computer.html) · [2](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-02-exploring-platform.html) · [3](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-03-getting-output-right.html) · [4](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-04-better-reports-with-f-strings.html) · [5](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-05-values-and-types.html) · [6](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-06-where-do-my-programs-live.html) · [7](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-07-what-python-actually-runs.html) · [8](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-08-inside-the-computer.html) · [9](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-09-talking-back.html) · [10](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-10-error-clinic.html) · [11](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-11-review-and-work-period.html)), the blue info box at the top: the "Slides: Lesson N slides (press S…)" text link is gone, replaced by a row of buttons (Slides, Practice, Quick Build on Lessons 3 and 5, Assignment on Lesson 11) and the note "Press S in the slides for speaker notes." Time, Expectations, overview, and Previous/Next links are unchanged.
    - [ ] Tabs now show as round pill buttons, with the open tab in a light box: the OS tabs on [Set Up Your Course Folder](https://peter.beens.ca/ics3u/course-folder.html), [Lesson 3](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-03-getting-output-right.html) and [Lesson 6](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-06-where-do-my-programs-live.html), and the [home page tour](https://peter.beens.ca/ics3u/index.html) (no box there).
    - [ ] Previous and Next, at the foot of every page (e.g. [Lesson 2](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-02-exploring-platform.html)): the links now show as small outlined buttons; the " · " separators are hidden.
    - [ ] [About](https://peter.beens.ca/ics3u/about.html), "What a Lesson Looks Like": a new first sentence linking to the home page tour.
    - [ ] [Home page](https://peter.beens.ca/ics3u/index.html), getting-started cards (#4 above): icon tiles, STEP labels, buttons pinned to the bottom; hover lift.
    - [ ] [Home page](https://peter.beens.ca/ics3u/index.html), Lessons section (#5 above): module panels and lesson rows; check the hooks for Module 1.
    - [ ] [Home page](https://peter.beens.ca/ics3u/index.html), "What a lesson looks like" tour (#7 above): the four tabs, the "click each tab" line, and the explanations.
    - [ ] [Set Up Your Course Folder](https://peter.beens.ca/ics3u/course-folder.html) (2026-12-08): OS tabs, the folder-tree window, naming-rule rows, and the backup diagram.
    - [ ] Prediction box (2026-12-08): try Lock in, Compare, and Copy in a [Lesson 1 step-through](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-01-ask-the-computer.html) and on a slide ([Lesson 1 slides](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-01-ask-the-computer-slides.html)); the teacher write-up on [How a Lesson Works](https://peter.beens.ca/ics3u/how-a-lesson-works.html#prediction-box).
    - [ ] Slide theme (2026-12-08), e.g. [Lesson 1 slides](https://peter.beens.ca/ics3u/modules/module-01-about-this-computer/lesson-01-ask-the-computer-slides.html): say yes or no to the two optional tweaks (a grey rule under table headers; no tint on inline code).
    - [ ] [Home page tour](https://peter.beens.ca/ics3u/index.html): screenshots retaken, so the lesson plan tab now shows the new info box.
  - [ ] Not changed, possible next steps: At a Glance redesign on lesson plans; the red "For teachers" banner (still the callout's red); Before You Begin's three numbered computer options and checklist; Scope and Sequence module headings (Ready/Planned badges); planned module overviews (their planned-lesson tables feed `build_coverage.py`, so keep them as tables or update the script).

After the home page: apply what works to module overviews and lesson plans (At a Glance).

### Module 7: Software Development Project, all lessons (built 2026-12-11; awaiting author review)

Eleven lessons (plans and slides), the project assignment, a project templates page, a Skill Builder, answer keys, and two reference solutions. There is no Practice page, no Quick Builds, and no module test: status reports and the project are the written work. The overview, navbar, sidebar, and home panel are now Ready. Every lesson clock adds to 75 minutes. Coverage: 50 of 57 taught, 57 of 57 planned.

- [x] Part 1, the class project "Lab Health Check" (Lessons 1–3): the specification, a Gantt chart, a skeleton that is a contract (three parallel lists of equal length), a deliberate integration bug, and a five-scenario test plan. Reference: `answer-keys/module-07-software-project/solutions/lab_health_check.py`.
- [x] Part 2 (Lessons 4–11): interviews and questionnaires, structure chart and interface design, test plan first, three work periods with mini-lessons (documentation, debugging, conventions) and a written status report each, test and fix, present. The running example is a dry-run Downloads Organizer.
- [x] 38 example programs (`l01`–`l10`, the skeleton, and twelve `sb_` Skill Builder programs); 25 notebooks built. Step-throughs: 62 of 62 match CPython in Chromium. Render exit 0; link check 194 pages, 0 problems, no links to answer keys.
- [x] `assignment.qmd` (the project, with rubric), `project-templates.qmd` (specification, design, Gantt, test plan, bug report, status report, user guide, feedback form), `skill-builder.qmd` (12 programs).
- [ ] Author review. Links go to the published site; before you push, run `quarto preview site`.
  - [ ] [Home page](https://peter.beens.ca/ics3u/index.html) Module 7 panel, [Module 7 overview](https://peter.beens.ca/ics3u/modules/module-07-software-project/index.html), and [Expectation Coverage](https://peter.beens.ca/ics3u/expectation-coverage.html).
  - [ ] Lessons 1–11 plans and slides. Look hardest at: Lesson 1 (the 49-of-500 rounding example is deliberate), Lesson 2 (rating thresholds are suggestions), Lesson 3 (the integration bug and the `IndexError` line), Lesson 11 (presentation timing for your class size).
  - [ ] The [project](https://peter.beens.ca/ics3u/modules/module-07-software-project/assignment.html), [project templates](https://peter.beens.ca/ics3u/modules/module-07-software-project/project-templates.html), and [Skill Builder](https://peter.beens.ca/ics3u/modules/module-07-software-project/skill-builder.html).
  - [ ] Answer keys and solutions in `answer-keys/module-07-software-project/` (repository only).
  - [ ] Decision for you: the 16 hours are 11 lessons of 75 minutes (about 14 h), leaving 2–3 periods for project time or a second presentation period. The overview says so; confirm that's how you want to use them.
  - [ ] Decision for you: the project documents are templates on a page. Google Docs or Word versions are still on the list (Next, item 3).
  - [ ] Decision for you: no Module 7 test and no final-exam blueprint were written. Do you want a final-exam outline (code reading and tracing)?

### Module 6: Data Detective, all lessons (built 2026-12-11; awaiting author review)

All eleven lessons, practice (Lessons 1–10), two Quick Builds (Extension Report, Duplicate Finder), the Folder Detective assignment with a skeleton, answer keys, and a 60-mark test. The overview, navbar, sidebar, and home panel are now Ready. Every lesson clock adds to 75 minutes. Coverage reports no mismatches (44 of 57 taught, 57 of 57 planned).

- [x] 107 example programs and files, each run on Python 3.11; 105 notebooks built. Programs that read the real sample folder show sample output on the site; step-throughs use data copied from a real run. Only the Lesson 5 backup writes, and only new zips in `ics3u/backups`.
- [x] Plans and slides for Lessons 1–11 with teacher prompts at first uses (`os.walk()`, sorted insert and delete, structure charts and scope, backups and hashes, `csv.reader`, kWh, e-waste, ergonomics, tests and `check()`).
- [x] Practice (Lessons 1–10, each with Read and predict, Spot the mistake, Modify, Make, Code files), both Quick Builds, the assignment (Parts A–D) with `m06_folder_detective_skeleton.py` and `m06_assignment_read.py`.
- [x] Answer keys: Lessons 1–11, practice, both Quick Build marking notes, assignment marking (seeds 7 and 42 results), test and answers, four sample solutions; `answer-keys/README.md` updated.
- [x] Render, link check (169 pages, 0 problems, no links to answer keys), and Chromium: 131 of 133 step-throughs match CPython. The two exceptions are Lesson 1 Program B (plan and slides): same `FileNotFoundError` on line 5, but the browser says `/home/pyodide` and `[Errno 44]` where a real computer says `[Errno 2]`; the plan notes it. **Not verified:** the runnable `{pyodide}` Modify cells in Chromium (my test found no Run buttons; the code in them is the same as the step-through programs, run on CPython).
- [ ] Author review. Links go to the published site; before you push, run `quarto preview site`.
  - [ ] [Home page](https://peter.beens.ca/ics3u/index.html) Module 6 panel (Ready, 11 lessons, two Quick Build buttons, assignment row), navbar, [Module 6 overview](https://peter.beens.ca/ics3u/modules/module-06-data-detective/index.html), [Expectation Coverage](https://peter.beens.ca/ics3u/expectation-coverage.html).
  - [ ] Lessons 2–11 plans and slides under `modules/module-06-data-detective/`. Look hardest at: Lesson 7 (rate `$0.12` is an example; wattages and hours are invented), Lesson 8 (local recycling programs are not named: check them), Lesson 9 (health wording, not medical advice; made-up screen time), Lesson 10 (seeds 7 and 42), Lesson 11 (review game).
  - [ ] [Practice](https://peter.beens.ca/ics3u/modules/module-06-data-detective/practice.html), both Quick Builds, and the [assignment](https://peter.beens.ca/ics3u/modules/module-06-data-detective/assignment.html).
  - [ ] Answer keys, test, and solutions in `answer-keys/module-06-data-detective/` (repository only).
  - [ ] Decision for you: the sample folder's `lab-power-readings.csv` actually holds screen-time minutes, not watts (the tool reuses one generator). Lesson 7 therefore builds its own `lab_devices.csv`. Fix the tool, or rename the file?

### Module 5: On the Network, all lessons (built 2026-12-10; awaiting author review)

All ten lessons, practice, two Quick Builds, the assignment, and answer keys. The overview, navbar, sidebar, and home panel are now Ready. Every lesson clock adds to 75 minutes. Coverage reports no mismatches (37 of 57 taught, 57 of 57 planned).

- [x] 93 example programs and files (Lessons 1–10, the assignment read program, the skeleton, the Lesson 8 starter page), each run on Python 3.11; notebooks built. Programs that use the real network run only on a real computer; the site shows them as code blocks with made-up sample output, and the step-throughs use made-up `.example` sites and documentation addresses.
- [x] Lesson plans and slides for Lessons 1–10, with teacher prompts at first uses (host names and IP addresses, private and public, loopback, lists and bounds, arrays, `.append()`, DNS, parallel lists, linear search, response time, `try` with several `except` blocks, test cases, files and modes, CSV, timestamps, megabits, URLs, ports, firewalls, packets, routers, data flow diagrams, distributed computing)
- [x] Practice (Lessons 1–9), Quick Builds (Speed Log Summary, Web Address Splitter), Assignment (Is It Me or the Wi-Fi?) with a skeleton
- [x] Answer keys: Lessons 1–10, practice, both Quick Build marking notes, assignment marking, Module 5 test (60 marks) and answers; run sample solutions in `answer-keys/module-05-on-the-network/solutions/`; listed in `answer-keys/README.md`
- [x] Render, link check across `docs/` (0 problems), and all 73 steppers (Lessons 1–10, practice, assignment) run in Chromium; every output matches CPython and every error is the intended one
- [x] The overview's Expectations line now includes A4.1 and A4.4, because the lessons are tagged with them
- [ ] Author review. Links go to the published site, so they work after you push; before that, run `quarto preview site` and open the same path.
  - Site-wide
    - [ ] [Home page](https://peter.beens.ca/ics3u/index.html): the Module 5 panel is Ready, with 10 lesson rows, two Quick Build buttons, and an assignment row.
    - [ ] Modules menu in the navbar: "5. On the Network" no longer says "(planned)".
    - [ ] [Expectation Coverage](https://peter.beens.ca/ics3u/expectation-coverage.html): Module 5's column links every lesson.
  - [ ] [Module 5 overview](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/index.html): lesson rows replace the Planned callout and Planned Lessons table; Assignment and Practising sections rewritten.
  - Lesson plans and slides
    - [ ] Lesson 1, Who Am I on the Network?: [lesson plan](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-01-who-am-i-on-the-network.html) · [slides](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-01-who-am-i-on-the-network-slides.html). The real-network programs (`whoami`, `lookup`, the timers, the log, the download test, the port check) are plain code blocks with made-up sample output; no real host name, address, or MAC is published. The browser cell's `emscripten` answer is the "where does my code run?" moment.
    - [ ] Lesson 2, Lists, Properly: [lesson plan](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-02-lists-properly.html) · [slides](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-02-lists-properly-slides.html). Look at the bounds and `IndexError` prompts, the "most languages call this an array" line (A1.5), and the mutable-list contrast with Module 4's strings.
    - [ ] Lesson 3, Names to Numbers: DNS: [lesson plan](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-03-names-to-numbers-dns.html) · [slides](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-03-names-to-numbers-dns-slides.html). Look at parallel lists, linear search (with a pointer to Module 6 for faster searches), and the `nslookup` OS tabs.
    - [ ] Lesson 4, How Far Away Is That Server?: [lesson plan](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-04-how-far-away-is-that-server.html) · [slides](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-04-how-far-away-is-that-server-slides.html). Look at the lowest/highest loop, why `lowest` starts at `times[0]`, and when `min()`/`max()` are introduced (after the loop, not instead of it).
    - [ ] Lesson 5, When the Network Fails: [lesson plan](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-05-when-the-network-fails.html) · [slides](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-05-when-the-network-fails-slides.html). Look at the `except` order (`gaierror`, `TimeoutError`, `OSError`), the normal/boundary/bad test cases (A4.5), and division by zero and square roots of negatives (B3.3).
    - [ ] Lesson 6, Keep a Log: [lesson plan](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-06-keep-a-log.html) · [slides](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-06-keep-a-log-slides.html). File writing works in the step-through boxes (checked in Chromium). Look at `"w"` versus `"a"`, `newline=""`, and the heading-only-once Make. The assignment is introduced here.
    - [ ] Lesson 7, Downloading a Web Page: [lesson plan](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-07-downloading-a-web-page.html) · [slides](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-07-downloading-a-web-page-slides.html). The overview planned to read the sample folder generator's download code here; its `--download` option isn't built, so the teacher note points to `l07_download_speed.py` instead. Check the bytes-to-megabits arithmetic.
    - [ ] Lesson 8, Be the Server: [lesson plan](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-08-be-the-server.html) · [slides](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-08-be-the-server-slides.html). The starter page downloads directly (`_quarto.yml` now copies `examples/*.html`). Look at the `localhost` fallback, the "start the server in a folder with only your page" warning, the firewall prompt, and the port-scanning rule.
    - [ ] Lesson 9, How the Internet Works: [lesson plan](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-09-how-the-internet-works.html) · [slides](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-09-how-the-internet-works-slides.html). Look at netsim, the Mermaid data flow diagram (B2.4), the per-hop delay program, and the distributed-computing prompt (D2.1).
    - [ ] Lesson 10, Review and Assignment Work Period: [lesson plan](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-10-review-and-work-period.html) · [slides](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/lesson-10-review-and-work-period-slides.html). Look at the six review rounds, the lightning round, and the test check-in topics.
  - Student pages
    - [ ] [Practice](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/practice.html): sections for Lessons 1–9 (Lessons 8 and 9 have no spot-the-mistake). The Lesson 6 `FileNotFoundError` says `[Errno 44]` in the browser and `[Errno 2]` in Thonny.
    - [ ] [Quick Build: Speed Log Summary](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/quick-build-speed-log-summary.html): average 66.29, fastest day 7, slowest day 6, two days below 25.
    - [ ] [Quick Build: Web Address Splitter](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/quick-build-web-address-splitter.html): `split_url()` returns three values; the no-path case.
    - [ ] [Assignment: Is It Me or the Wi-Fi?](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/assignment.html) and its [skeleton](https://peter.beens.ca/ics3u/modules/module-05-on-the-network/examples/m05_network_check_skeleton.py): needs a real network, and school networks may block outside connections; check with IT (the overview's teacher notes say so).
  - Answer keys (in the repository, not on the site)
    - [ ] [Module 5 test](answer-keys/module-05-on-the-network/module-05-test.md) and [answers](answer-keys/module-05-on-the-network/module-05-test-answers.md): 60 marks (reading and tracing 30, concepts 16, writing code 14).
    - [ ] [Assignment marking](answer-keys/module-05-on-the-network/assignment-marking.md), [Speed Log Summary marking](answer-keys/module-05-on-the-network/quick-build-speed-log-summary-marking.md), [Web Address Splitter marking](answer-keys/module-05-on-the-network/quick-build-web-address-splitter-marking.md), [practice answers](answer-keys/module-05-on-the-network/practice-answers.md).
    - [ ] Lesson answers: [1](answer-keys/module-05-on-the-network/lesson-01-answers.md) · [2](answer-keys/module-05-on-the-network/lesson-02-answers.md) · [3](answer-keys/module-05-on-the-network/lesson-03-answers.md) · [4](answer-keys/module-05-on-the-network/lesson-04-answers.md) · [5](answer-keys/module-05-on-the-network/lesson-05-answers.md) · [6](answer-keys/module-05-on-the-network/lesson-06-answers.md) · [7](answer-keys/module-05-on-the-network/lesson-07-answers.md) · [8](answer-keys/module-05-on-the-network/lesson-08-answers.md) · [9](answer-keys/module-05-on-the-network/lesson-09-answers.md) · [10](answer-keys/module-05-on-the-network/lesson-10-answers.md)

### Module 4: Passwords and Secret Messages, all lessons (built 2026-12-10; awaiting author review)

Lessons 1–2 were built first as a partly written module; Lessons 3–11 complete it, and the overview, navbar, sidebar, and home panel are now Ready. Every lesson clock adds to 75 minutes. Coverage reports no mismatches (35 of 57 taught, 57 of 57 planned).

- [x] 80 more example programs (Lessons 3–11, the assignment read program, two skeletons), each run on Python 3.11; notebooks built. `l06_check_password.py` imports `l06_password_tools.py`, so it runs only with both files in one folder.
- [x] Lesson plans and slides for Lessons 3–11, with teacher prompts at first uses (indexes, slices, immutable strings, methods, test methods, `in`, `return` in a loop, global constants, test plans, your own module, counting possibilities, `break`, `secrets`, hashing, salt, `%` wraparound, malware, `endswith`)
- [x] Practice (Lessons 1–10, including a cryptography research task after Lesson 9), Quick Builds (Username Maker, File Name Cleaner), Assignment (Password Toolkit) with two skeleton files
- [x] Answer keys: Lessons 3–11, practice, both Quick Build marking notes, assignment marking, Module 4 test (60 marks) and answers; run sample solutions in `answer-keys/module-04-passwords-and-secret-messages/solutions/`; listed in `answer-keys/README.md`
- [x] Render, link check across `docs/` (0 problems), and all 72 steppers on the new and changed pages (Lessons 3–11, practice, assignment) run in Chromium; every output matches CPython (the stepper also echoes typed input) and every error is the intended one
- [x] Also fixed: Module 3 lesson clocks flagged by the audit (Lessons 2, 3, 5, 8) now add to 75
- [ ] Author review. Links go to the published site, so they work after you push; before that, run `quarto preview site` and open the same path.
  - Site-wide
    - [ ] [Home page](https://peter.beens.ca/ics3u/index.html): the Module 4 panel is Ready, with 11 lesson rows, two Quick Build buttons, and an assignment row.
    - [ ] Modules menu in the navbar: "4. Passwords and Secret Messages" no longer says "(in progress)".
    - [ ] [Expectation Coverage](https://peter.beens.ca/ics3u/expectation-coverage.html): Module 4's column links every lesson.
  - [ ] [Module 4 overview](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/index.html): lesson rows replace the In progress callout and Planned Lessons table; Assignment and Practising sections rewritten; a new teacher note on imports.
  - Lesson plans and slides
    - [ ] Lesson 3, Strings Up Close: [lesson plan](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-03-strings-up-close.html) · [slides](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-03-strings-up-close-slides.html). Look at the index boxes, the password mask, the colour-code split (`0f766e`), and the immutable-string `TypeError`.
    - [ ] Lesson 4, String Methods: [lesson plan](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-04-string-methods.html) · [slides](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-04-string-methods-slides.html). Look at the character-counting loop, the `"-5".isdigit()` surprise, and the discarded-result bug (no error message).
    - [ ] Lesson 5, Writing Functions: [lesson plan](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-05-writing-functions.html) · [slides](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-05-writing-functions-slides.html). Look at `return` inside a loop, the early `else: return False` bug, and the local/global prompt (the course avoids the `global` keyword).
    - [ ] Lesson 6, Password Strength Checker: [lesson plan](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-06-password-strength-checker.html) · [slides](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-06-password-strength-checker-slides.html). Imports don't work in the browser, so the module demo runs on the classroom computer; check the Prepare line and the notebook note. Look at the test-plan program and the "Is the scoring fair?" discussion.
    - [ ] Lesson 7, How Long to Crack?: [lesson plan](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-07-how-long-to-crack.html) · [slides](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-07-how-long-to-crack-slides.html). The guess-speed and passphrase programs are runnable cells (timing and `secrets`), not step-throughs. Check the 10-billion-guesses figure and the length-beats-complexity numbers. The overview's "uses the Module 3 benchmark" became a guess-speed program.
    - [ ] Lesson 8, How Websites Store Passwords: [lesson plan](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-08-how-websites-store-passwords.html) · [slides](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-08-how-websites-store-passwords-slides.html). Look at the hashing and salt prompts, the SHA-256 caveat (real sites use bcrypt/Argon2), and the Have I Been Pwned note (class address only).
    - [ ] Lesson 9, Why Simple Ciphers Fail: [lesson plan](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-09-why-simple-ciphers-fail.html) · [slides](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-09-why-simple-ciphers-fail-slides.html). Look at the `%` wraparound, brute force, frequency analysis (al-Kindi), and the real-encryption prompt for D2.1; the research task is in the practice.
    - [ ] Lesson 10, Malware and a Protection Plan: [lesson plan](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-10-malware-and-a-protection-plan.html) · [slides](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-10-malware-and-a-protection-plan-slides.html). Look at the malware table, the double-extension and link-reading programs, the eight-part plan, and the OS tabs for showing file extensions. Screenshots only: no real malware or phishing sites.
    - [ ] Lesson 11, Review and Assignment Work Period: [lesson plan](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-11-review-and-work-period.html) · [slides](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/lesson-11-review-and-work-period-slides.html). Look at the six review rounds, the lightning round, and the test check-in topics.
    - [ ] Lesson 2 now links to Lesson 3 (it named it in plain text before).
  - Student pages
    - [ ] [Practice](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/practice.html): sections for Lessons 3–10. The Lesson 8 spot-the-mistake error reads `'_sha2.SHA256Type' object` in the browser and `'_hashlib.HASH' object` in Thonny; the answer key says so.
    - [ ] [Quick Build: Username Maker](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/quick-build-username-maker.html): first initial + six letters of the cleaned last name + two-digit year (`alovela29`, `gobrien28`).
    - [ ] [Quick Build: File Name Cleaner](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/quick-build-file-name-cleaner.html): `keep_char()` and `clean_name()`, with a stretch for repeated hyphens.
    - [ ] [Assignment: Password Toolkit](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/assignment.html) and its skeletons ([password_tools.py](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/examples/m04_password_tools_skeleton.py), [password_app.py](https://peter.beens.ca/ics3u/modules/module-04-passwords-and-secret-messages/examples/m04_password_app_skeleton.py)): the score is out of 6 here (Lesson 6's was out of 5, because the assignment adds a small-letter point). Check that's not confusing.
  - Answer keys (in the repository, not on the site)
    - [ ] [Module 4 test](answer-keys/module-04-passwords-and-secret-messages/module-04-test.md) and [answers](answer-keys/module-04-passwords-and-secret-messages/module-04-test-answers.md): 60 marks (reading and tracing 30, concepts 16, writing code 14).
    - [ ] [Assignment marking](answer-keys/module-04-passwords-and-secret-messages/assignment-marking.md), [Username Maker marking](answer-keys/module-04-passwords-and-secret-messages/quick-build-username-maker-marking.md), [File Name Cleaner marking](answer-keys/module-04-passwords-and-secret-messages/quick-build-file-name-cleaner-marking.md), [practice answers](answer-keys/module-04-passwords-and-secret-messages/practice-answers.md).
    - [ ] Lesson answers: [1](answer-keys/module-04-passwords-and-secret-messages/lesson-01-answers.md) · [2](answer-keys/module-04-passwords-and-secret-messages/lesson-02-answers.md) · [3](answer-keys/module-04-passwords-and-secret-messages/lesson-03-answers.md) · [4](answer-keys/module-04-passwords-and-secret-messages/lesson-04-answers.md) · [5](answer-keys/module-04-passwords-and-secret-messages/lesson-05-answers.md) · [6](answer-keys/module-04-passwords-and-secret-messages/lesson-06-answers.md) · [7](answer-keys/module-04-passwords-and-secret-messages/lesson-07-answers.md) · [8](answer-keys/module-04-passwords-and-secret-messages/lesson-08-answers.md) · [9](answer-keys/module-04-passwords-and-secret-messages/lesson-09-answers.md) · [10](answer-keys/module-04-passwords-and-secret-messages/lesson-10-answers.md) · [11](answer-keys/module-04-passwords-and-secret-messages/lesson-11-answers.md)

### Module 3: Benchmark Lab, all lessons (built 2026-12-10; awaiting author review)

Built to the Module 2 pattern. All 13 overview codes are covered by lesson tags; the coverage script reports no mismatches (31 of 57 taught, 57 of 57 planned). The overview's 11 planned lessons became 10 lessons plus the test, as planned.

- [x] 87 example programs (Lessons 1–10, assignment read and skeleton), each run on Python 3.11. Timing programs run in runnable cells or on the classroom computer; step-through boxes hold only short loops. The reaction timers and skeletons need a keyboard, so they're local only.
- [x] Lesson plans 1–10 and slide decks, with teacher prompts at first uses (`for` and `range()`, `time.perf_counter()`, counters and accumulators, `+=`, nested loops, flags, `break`, the median, WebAssembly, `while`, infinite loops, `random`, `random.shuffle()`, list indexes, flow charts, pseudocode, `def`, `return`, local variables, debug prints, off-by-one errors, tracing)
- [x] Practice page (Lessons 1–9), Quick Builds (Download Time Table, Study Timer), Assignment (Typing Speed Test) with skeleton
- [x] Answer keys in `answer-keys/module-03-benchmark-lab/`: Lessons 1–10, practice, both Quick Build marking notes and the assignment marking notes (run sample solutions, a sample `benchmark.py`, and a sample benchmark report), Module 3 test (60 marks) and answers; listed in `answer-keys/README.md`
- [x] Overview (lesson rows, Planned callout removed), Module 3 sidebar, navbar label, home page panel (Ready, lesson rows), Scope and Sequence ("first functions" wording)
- [x] Notebooks (85 for Module 3), coverage, render, link check across `docs/` (0 problems), and all 66 Module 3 steppers run in Chromium: every output and error as expected
- [x] Fixes found while checking: two practice programs behaved differently in the browser (a 1000-pass loop hit the 2,000-step limit; `time.sleep("2")` gives a different error in Pyodide), so both were rewritten. The feedback link broke on titles with "…" (Lesson 5); `url_encode` in `site/_extensions/lesson-tools/lesson-tools.lua` now uses an explicit ASCII class.
- [ ] Author review. Each item is one page. Links go to the published site, so they work after you push; before that, run `quarto preview site` and open the same path. Answer keys aren't on the site, so they link to files in the repository.
  - Site-wide
    - [ ] [Home page](https://peter.beens.ca/ics3u/index.html), Lessons section: the Module 3 panel is now Ready, with 10 lesson rows, Quick Build buttons, and an assignment row. Check the one-line hooks.
    - [ ] Modules menu in the navbar (any page): "3. Benchmark Lab" no longer says "(planned)".
    - [ ] Module 3 sidebar (open any Module 3 page, e.g. the [overview](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/index.html)): same sections and "Lesson 1 plan" labels as Modules 1 and 2.
    - [ ] [Scope and Sequence](https://peter.beens.ca/ics3u/scope-and-sequence.html#module-3-benchmark-lab-14-h), Module 3: "reading and modifying first functions" became "first functions (reading, modifying, and writing short ones with `def`)", because Lesson 8 and the assignment have students write functions.
    - [ ] [Expectation Coverage](https://peter.beens.ca/ics3u/expectation-coverage.html): Module 3's column now links to lessons; 31 of 57 taught.
    - [ ] Feedback link on [Lesson 5](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-05-keep-going-until.html): opens the GitHub form with the title "Lesson 5: Keep Going Until…" (the encoding fix affects every page's link, so try one other page too).
  - Module 3 overview (for teachers)
    - [ ] [Module 3 overview](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/index.html): lesson rows replace the planned-lesson table; Assignment and Practising sections rewritten; two new teacher notes ("Step-through boxes stop after 2,000 steps" and "Functions arrive late and lightly").
  - Lesson plans and slides (one item per lesson; check both pages)
    - [ ] Lesson 1, How Fast Is This Computer?: [lesson plan](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-01-how-fast-is-this-computer.html) · [slides](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-01-how-fast-is-this-computer-slides.html). Look at the `perf_counter()` teacher prompt and the replaced Module 2 review question (`if cores >= 8:` when `cores` is 4).
    - [ ] Lesson 2, Counting and Adding: [lesson plan](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-02-counting-and-adding.html) · [slides](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-02-counting-and-adding-slides.html). Look at the Gauss story, the loop-against-formula timing (the formula often shows `0.000000` in the browser), and the RAM/CPU teacher prompt.
    - [ ] Lesson 3, A Fair Benchmark Suite: [lesson plan](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-03-a-fair-benchmark-suite.html) · [slides](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-03-a-fair-benchmark-suite-slides.html). Look at the three-test suite, `break` (first met here), and the median-of-three explanation.
    - [ ] Lesson 4, Run It Everywhere: [lesson plan](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-04-run-it-everywhere.html) · [slides](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-04-run-it-everywhere-slides.html). Look at the WebAssembly and data-centre teacher prompt, and the class table. Colab values are still unconfirmed (Next, item 4).
    - [ ] Lesson 5, Keep Going Until…: [lesson plan](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-05-keep-going-until.html) · [slides](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-05-keep-going-until-slides.html). Look at the two infinite-loop examples (the step-through box stops itself after 2,000 steps) and the OS-specific ways to stop a program.
    - [ ] Lesson 6, Reaction Timer: [lesson plan](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-06-reaction-timer.html) · [slides](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-06-reaction-timer-slides.html). The reaction timers need a real keyboard, so they run only on the classroom computer. Check that the seeded `random` examples are clear.
    - [ ] Lesson 7, Is Shuffle Really Random?: [lesson plan](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-07-is-shuffle-really-random.html) · [slides](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-07-is-shuffle-really-random-slides.html). Look at the 20-shuffle step-through (uneven on purpose), the 1000-shuffle runnable cell, and the two-dice chart.
    - [ ] Lesson 8, Plan It, Then Wrap It: [lesson plan](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-08-plan-it-then-wrap-it.html) · [slides](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-08-plan-it-then-wrap-it-slides.html). Look at the flow chart (a Mermaid diagram, checked in Chromium), the pseudocode style, and how much of `def`/`return` students are asked to write.
    - [ ] Lesson 9, Debugging a Loop: [lesson plan](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-09-debugging-a-loop.html) · [slides](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-09-debugging-a-loop-slides.html). Look at the three broken benchmarks and the method list (trace table, debug print, checking against the comment).
    - [ ] Lesson 10, Review and Assignment Work Period: [lesson plan](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-10-review-and-work-period.html) · [slides](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/lesson-10-review-and-work-period-slides.html). Look at the six review rounds, the lightning round, and the test check-in topics.
  - Student pages
    - [ ] [Practice](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/practice.html): a section for each of Lessons 1–9.
    - [ ] [Quick Build: Download Time Table](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/quick-build-download-time-table.html): sizes in MB, speeds in Mbps, times in minutes.
    - [ ] [Quick Build: Study Timer](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/quick-build-study-timer.html): the test constant (`SECONDS_PER_MIN = 0.01`) so it can be tested in class.
    - [ ] [Assignment: Typing Speed Test](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/assignment.html): Parts A–D and the success criteria. Part D needs the benchmark on two different computers; decide whether the browser counts as a second computer (it's allowed as written).
    - [ ] [Assignment skeleton](https://peter.beens.ca/ics3u/modules/module-03-benchmark-lab/examples/m03_typing_test_skeleton.py): two DONE functions, two TODO functions, and a TODO main loop; check it matches the assignment page.
  - Answer keys (in the repository, not on the site)
    - [ ] [Module 3 test](answer-keys/module-03-benchmark-lab/module-03-test.md) and [answers](answer-keys/module-03-benchmark-lab/module-03-test-answers.md): 60 marks (reading and tracing 30, benchmarks, planning and computers 16, basics 14). Question 16 asks students to write a function.
    - [ ] [Assignment marking notes](answer-keys/module-03-benchmark-lab/assignment-marking.md): Part A answers (including the trace for question 6), checklists, levels, a sample solution, and a sample benchmark report (its browser figures are illustrative).
    - [ ] [Download Time Table marking](answer-keys/module-03-benchmark-lab/quick-build-download-time-table-marking.md) and [Study Timer marking](answer-keys/module-03-benchmark-lab/quick-build-study-timer-marking.md): checklists, check values, and run sample solutions.
    - [ ] [Practice answers](answer-keys/module-03-benchmark-lab/practice-answers.md).
    - [ ] Lesson answers: [1](answer-keys/module-03-benchmark-lab/lesson-01-answers.md) · [2](answer-keys/module-03-benchmark-lab/lesson-02-answers.md) · [3](answer-keys/module-03-benchmark-lab/lesson-03-answers.md) · [4](answer-keys/module-03-benchmark-lab/lesson-04-answers.md) · [5](answer-keys/module-03-benchmark-lab/lesson-05-answers.md) · [6](answer-keys/module-03-benchmark-lab/lesson-06-answers.md) · [7](answer-keys/module-03-benchmark-lab/lesson-07-answers.md) · [8](answer-keys/module-03-benchmark-lab/lesson-08-answers.md) · [9](answer-keys/module-03-benchmark-lab/lesson-09-answers.md) · [10](answer-keys/module-03-benchmark-lab/lesson-10-answers.md). The [Lesson 8 answers](answer-keys/module-03-benchmark-lab/lesson-08-answers.md) include a sample `benchmark.py` and a note that its string test runs much faster inside a function (a CPython optimization), which students may notice.
  - Curriculum wording
    - [ ] My paraphrases of the codes in the teacher notes (Lessons 1–9), checked against `references/official-curriculum/ics3u-expectations.md`. I fixed B2.4 in Lesson 8 ("programming tools", not "planning tools").

### Module 2: Spec Checker, all lessons (built 2026-12-10; awaiting author review)

Built to Module 1's pattern and the new visual styles (lesson rows, info-buttons, pill OS tabs, Previous/Next buttons). All 17 overview codes are covered by lesson tags; the coverage script reports no mismatches (26 of 57 taught, 57 of 57 planned).

- [x] 86 example programs (Lessons 1–11, assignment read and starter), each run on Python 3.11; browser values used on purpose (1 core; a pretend 4.096 GB drive, half full)
- [x] Lesson plans 1–11 and slide decks, with teacher prompts at first uses (`os.cpu_count()`, `shutil.disk_usage()`, `//` and `%`, IPO charts, `if`/`else`, `elif`, `and`/`or`/`not`, `try`/`except`, friendly messages, test cases, specifications, constants, `.strip()`/`.lower()`, a first loop, peripherals, checking a formula with an example); error slides use Module 1's PREDICT THE ERROR wording
- [x] Practice page (sections for Lessons 1–10), Quick Builds (Storage Unit Converter, Battery Life Estimator), Assignment (Will It Run?) with starter file
- [x] Answer keys in `answer-keys/module-02-spec-checker/`: Lessons 1–11, practice, both Quick Build marking notes and the assignment marking notes (with run sample solutions), Module 2 test (60 marks) and answers; listed in `answer-keys/README.md`
- [x] Overview (lesson rows, Planned callout removed), Module 2 sidebar, navbar label, home page panel (Ready, lesson rows), Scope and Sequence summary
- [x] Notebooks (84 for Module 2), coverage, render, link check across `docs/` (0 problems), and all 106 Module 2 steppers run in Chromium: every output and error as expected
- [ ] Author review. Each item is one page. Links go to the published site, so they work after you push; before that, run `quarto preview site` and open the same path. Answer keys aren't on the site, so they link to files in the repository.
  - Site-wide
    - [ ] [Home page](https://peter.beens.ca/ics3u/index.html), Lessons section: the Module 2 panel is now Ready, with 11 lesson rows, Quick Build buttons, and an assignment row. It starts closed (Module 1 stays open); say if it should be open too. Check the one-line hooks.
    - [ ] Modules menu in the navbar (any page, e.g. [Scope and Sequence](https://peter.beens.ca/ics3u/scope-and-sequence.html)): "2. Spec Checker" no longer says "(planned)".
    - [ ] Module 2 sidebar (open any Module 2 page, e.g. the [overview](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/index.html)): For teachers, For the class, and For students sections like Module 1's. The labels read "Lesson 1 plan", copying Module 1; decide whether both modules should say "Lesson 1 lesson plan" or similar, given your "always lesson plan" rule.
    - [ ] [Scope and Sequence](https://peter.beens.ca/ics3u/scope-and-sequence.html#module-2-spec-checker-15-h), Module 2: "Taught explicitly" now includes rounding, constants, `.strip()`/`.lower()`, and the hypotenuse formula; only the loop stays under "Met through modifying".
    - [ ] [Expectation Coverage](https://peter.beens.ca/ics3u/expectation-coverage.html): Module 2's column now links to lessons; 26 of 57 taught.
  - Module 2 overview (for teachers)
    - [ ] [Module 2 overview](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/index.html): lesson rows replace the planned-lesson table, the Planned callout is gone, and the Assignment and Practising sections are rewritten. Two new teacher notes: "The browser is a different computer" and "Loops are a preview". Check the lesson hooks (my drafts, same as the home page).
  - Lesson plans and slides (one item per lesson; check both pages)
    - [ ] Lesson 1, How Many Cores?: [lesson plan](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-01-how-many-cores.html) · [slides](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-01-how-many-cores-slides.html). Look at the browser's "1 core" teaching point; the Make (`report_card_v2.py`) assumes students kept their Module 1 assignment in `toolkit/`.
    - [ ] Lesson 2, Bytes to Gigabytes: [lesson plan](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-02-bytes-to-gigabytes.html) · [slides](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-02-bytes-to-gigabytes-slides.html). Look at the 1000 vs. 1024 explanation and the `^` logic-error example.
    - [ ] Lesson 3, How Full Is My Drive?: [lesson plan](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-03-how-full-is-my-drive.html) · [slides](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-03-how-full-is-my-drive-slides.html). Look at the OS tabs for USB key paths (Windows, macOS, Linux).
    - [ ] Lesson 4, Asking the User: [lesson plan](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-04-asking-the-user.html) · [slides](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-04-asking-the-user-slides.html). Look at the IPO chart and the battery IPO chart that feeds Lesson 5's Quick Build.
    - [ ] Lesson 5, Making Decisions: [lesson plan](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-05-making-decisions.html) · [slides](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-05-making-decisions-slides.html). Look at the two `l05_room` step-throughs (50 and 120 free).
    - [ ] Lesson 6, More Than Two Choices: [lesson plan](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-06-more-than-two-choices.html) · [slides](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-06-more-than-two-choices-slides.html). Look at the `or "yes"` mistake and the wrong-order `elif` example.
    - [ ] Lesson 7, When Users Type Nonsense: [lesson plan](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-07-when-users-type-nonsense.html) · [slides](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-07-when-users-type-nonsense-slides.html). Look at the friendly-messages table; the note that loops for asking again wait until Module 3.
    - [ ] Lesson 8, Testing with a Test Plan: [lesson plan](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-08-testing-with-a-test-plan.html) · [slides](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-08-testing-with-a-test-plan-slides.html). Look at the eight-row test plan table (tests 5 and 8 fail on purpose); the test plan format, which the assignment reuses.
    - [ ] Lesson 9, Will This Game Run?: [lesson plan](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-09-will-this-game-run.html) · [slides](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-09-will-this-game-run-slides.html). Look at the first `for` loop (reading and modifying only, before Module 3); the OS tabs for finding RAM and the graphics card.
    - [ ] Lesson 10, Peripherals and People: [lesson plan](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-10-peripherals-and-people.html) · [slides](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-10-peripherals-and-people-slides.html). Look at the pixels-per-inch maths and the "who needs what" table.
    - [ ] Lesson 11, Review and Assignment Work Period: [lesson plan](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-11-review-and-work-period.html) · [slides](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/lesson-11-review-and-work-period-slides.html). Look at the six review rounds, the lightning round, and the test check-in topics.
  - Student pages
    - [ ] [Practice](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/practice.html): a section for each of Lessons 1–10 (read and predict, spot the mistake, modify, make, code files). Lesson 8 has no spot-the-mistake; its read section is a test-plan exercise.
    - [ ] [Quick Build: Storage Unit Converter](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/quick-build-storage-unit-converter.html): requirements, check values, and success criteria.
    - [ ] [Quick Build: Battery Life Estimator](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/quick-build-battery-life-estimator.html): Level 4 asks for a capacity check, but `elif` isn't taught until Lesson 6, so students would use a separate `if`. Keep or drop that requirement.
    - [ ] [Assignment: Will It Run?](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/assignment.html): Parts A–D, the success criteria, and the "pick a program" step. Part C requires ten or more tests.
    - [ ] [Assignment starter file](https://peter.beens.ca/ics3u/modules/module-02-spec-checker/examples/m02_will_it_run_starter.py): its comments must match the assignment page (six Part A answers; Part C in a document or as comments).
    - [ ] Decide the format for written work before students start the assignment (Next, item 3): the test plan table and the recommendation paragraph are the first long written parts.
  - Answer keys (in the repository, not on the site)
    - [ ] [Module 2 test](answer-keys/module-02-spec-checker/module-02-test.md) and [answers](answer-keys/module-02-spec-checker/module-02-test-answers.md): 60 marks (reading and tracing 30, specifications and testing 16, basics 14). Check the mark allocation and the difficulty.
    - [ ] [Assignment marking notes](answer-keys/module-02-spec-checker/assignment-marking.md): Part A answers, checklists, levels, and a sample solution that uses only Module 2 constructs (no functions or loops).
    - [ ] [Storage Unit Converter marking](answer-keys/module-02-spec-checker/quick-build-storage-unit-converter-marking.md) and [Battery Life Estimator marking](answer-keys/module-02-spec-checker/quick-build-battery-life-estimator-marking.md): checklists, check values, and run sample solutions.
    - [ ] [Practice answers](answer-keys/module-02-spec-checker/practice-answers.md): browser outputs (1 core, the pretend 4 GB drive).
    - [ ] Lesson answers: [1](answer-keys/module-02-spec-checker/lesson-01-answers.md) · [2](answer-keys/module-02-spec-checker/lesson-02-answers.md) · [3](answer-keys/module-02-spec-checker/lesson-03-answers.md) · [4](answer-keys/module-02-spec-checker/lesson-04-answers.md) · [5](answer-keys/module-02-spec-checker/lesson-05-answers.md) · [6](answer-keys/module-02-spec-checker/lesson-06-answers.md) · [7](answer-keys/module-02-spec-checker/lesson-07-answers.md) · [8](answer-keys/module-02-spec-checker/lesson-08-answers.md) · [9](answer-keys/module-02-spec-checker/lesson-09-answers.md) · [10](answer-keys/module-02-spec-checker/lesson-10-answers.md) · [11](answer-keys/module-02-spec-checker/lesson-11-answers.md). Local outputs come from a 10-core Mac; browser outputs are given where they differ.
  - Curriculum wording
    - [ ] My paraphrases of the codes in the teacher notes (B2.5 and B3.3 in Lesson 7, B4.4 and A4.5 in Lesson 8, C1.2 in Lesson 9, and B1.1, B3.2, and C1.3 in Lesson 10), checked against `references/official-curriculum/ics3u-expectations.md`.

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
6. As modules are built: remove "(planned)" labels and Draft callouts; give each module a sidebar like Module 1's (done for Modules 2–5); check network lessons against school IT constraints.

7. Dress up pages with graphics. Identify pages that read as plain text and would benefit from a diagram, icon, illustration, or visual callout (candidates: Module 7's life-cycle loop and Gantt chart, structure charts, the Module 6 sample-folder tree, network diagrams in Module 5). Decide per page what the graphic should *teach*, not just decorate; follow the icon and style rules in `site/README.md`; check light and dark and 390 px.
8. Decide whether students need a downloadable test-file pack (for example a zip of PDFs, JPEGs, and other everyday files). Question to settle: `make_sample_folder.py` already generates a sample folder (valid PNGs, WAVs, CSVs, text, Python files, zips), so the Module 6 assignments don't need a download. The gap is real-world types it doesn't make (`.pdf`, `.jpg`, `.docx`, `.mp3`), which Module 7's Downloads Organizer and Photo Organizer projects care about. Options: (a) add those types to the generator (small valid PDF and JPEG written by hand; no download needed); (b) offer an optional zip, licence-checked; (c) do nothing. Recommendation: (a).

9. Page for teachers in other jurisdictions: "Using this course outside Ontario". Teachers send the author a URL to their curriculum expectations (preferred) or the expectations themselves, by a link to the feedback form or a new issue template. The author maps the expectations to the course's lessons and publishes (a) a **compliance report** per jurisdiction (which expectations are met, partly met, or not met, by lesson) and (b) where gaps exist, a **supplement** that closes them (extra lessons, activities, or readings). Presentation to decide: one page per jurisdiction and course code (for example "Manitoba, course code ..."), linked from a short index page, or a pop-up or tab on each module page that shows the local codes. Open points: which expectation text can be quoted (AGENTS.md allows only short quotations; check each ministry's terms); keep jurisdiction material in `site/jurisdictions/`, outside the Ontario expectations file; extend `scripts/build_coverage.py` so it can read a second expectations file.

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
