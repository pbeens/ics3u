# Audit of `audit.md` (Meta-Audit)

**Date:** 11 December 2026  
**Auditor:** Antigravity  
**Target:** `audit.md` (Grok's 11 December 2026 full-course audit and fix list for Claude Code)  
**Method:** Source-level fact-checking of `audit.md`'s counts, quotes, defect diagnoses, pedagogical claims, and workflow instructions against `site/`, `answer-keys/`, `scripts/`, `docs/`, `README.md`, `tasks.md`, `decisions.md`, `project-docs/teaching-approach.md`, `.gitignore`, and `git` state.

---

## Executive Verdict

**`audit.md` is strong strategically, uneven factually in the details, and slightly risky in how it directs Claude Code.**

- **What holds up:** Grok's big-picture verdict is right. Modules 1–7 are a complete, coherent, read-before-write year of programming; **Computer Science in the World** is the real curriculum gap (7 of 57 expectations, 6 of 110 hours); the "Honesty → Defects → Textbook polish → New content" ordering is sensible; and the **Do not dilute** stop list accurately protects the project's core decisions.
- **Where `audit.md` breaks down:** A line-by-line check against the actual repository turns up **4 clear factual/diagnostic errors** (including a regex bug that misreported lesson clocks and hid a real 70-minute timing error), **5 notable overstatements or misquotes**, **9 real defects and stale claims that `audit.md` missed**, and **several governance/process gaps** where `audit.md` tells Claude Code to make author-decision or batched visual changes without approval or post-edit rebuild steps.

Use `audit.md` as the **starting outline**, not a blind checklist. Apply the corrections and additions below before handing work to Claude Code.

---

## 1. What `audit.md` Got Right (Verified)

These claims in `audit.md` were checked against the repository and confirmed accurate:

| Claim in `audit.md` | Verification result |
|---|---|
| 75 lesson plans across Modules 1–7 | **Confirmed:** 11 + 11 + 10 + 11 + 10 + 11 + 11 = 75 plans and 75 matching slide decks. |
| 50 of 57 expectations taught; 57 of 57 planned; 7 grey World codes | **Confirmed:** Exact 7 taught-nowhere codes are `D2.2`, `D2.3`, `D3.1`–`D3.5` (`D2.1` is taught in M4 L9 and M5 L9, and also planned in World). |
| No links to `answer-keys/` anywhere on the site | **Confirmed:** Zero Markdown links to `answer-keys` across all `.qmd` files in `site/`. |
| Answer-key inventory complete across Modules 1–7 | **Confirmed:** 17–27 files per module for M1–M6, plus 7 files in M7 (`lesson-answers.md` combines Lessons 1–11, plus project marking, Skill Builder answers, Downloads Organizer exemplar, and 2 reference solutions). |
| `scope-and-sequence.qmd` still wears a **Draft** callout and overclaims per-module Skill Builders and quizzes | **Confirmed** (`site/scope-and-sequence.qmd:6–8, 56, 76–78, 189`). |
| Scope and Sequence expectation lists lag behind M5 and M6 overviews | **Confirmed:** M5 omits `A4.1`, `A4.4`; M6 omits `A3.1`, `A4.1`. Modules 1–4, 7, and World all match exactly. |
| All 11 Module 7 lesson plan banners mention a nonexistent **practice** page | **Confirmed:** Every `lesson-01` through `lesson-11` plan (`line 10`) has that copy-pasted banner; Module 7 slides do not. |
| `skill-builder.qmd` mislabels *From Module N* on Items 2–5 | **Confirmed** (and see §3.1 below for two bigger Skill Builder defects Grok missed). |
| `lab-power-readings.csv` holds screen-time minutes | **Confirmed:** `site/tools/make_sample_folder.py:214` reuses `csv_text()` (screen-time generator). |
| `A4.2` is only tagged in 3 lessons across the entire course | **Confirmed:** Only M1 L4, M7 L7, and M7 L9 tag `A4.2`. |
| Module 5 Practice Lessons 8 and 9 have no **Spot the mistake** | **Confirmed** (`site/modules/module-05-on-the-network/practice.qmd`). |
| Module 1 overview hides staged assignment dates compared with Modules 2–6 | **Confirmed:** M1 overview mentions only the Lesson 11 work period, while M1 `assignment.qmd` starts Parts A1/B/C after Lesson 2. |
| Core honesty targets (`about.qmd` "being written", `index.qmd` trailing "full plan of all seven modules", `build_coverage.py` boilerplate) | **Confirmed.** |
| **Do not dilute** list | **Confirmed:** Faithfully captures `decisions.md` and `project-docs/teaching-approach.md`. |

---

## 2. Factual & Diagnostic Errors in `audit.md`

### 2.1 Lesson clock counts ("61 of 75" and "Module 3 Lesson 8 adds to 55") are a regex bug — and hid a real 70-minute error

- **What `audit.md` says (lines 31, 161):** *"61 of 75 lesson plans already add to 75 at the `##` level"* and *"Module 3 Lesson 8's top-level `##` clocks add to 55 (Modify/Make sit in subsections or homework)."*
- **What is actually in the repo:** **74 of 75** lesson plans add to 75 minutes at the `##` level.
  - Grok's parser evidently matched `\((\d+) min\)` (requiring `)` immediately after `min`), which silently skipped **13** `## Make:` headings phrased `(10 min, then homework)`, `(5 min, then homework)`, or `(20 min, then homework)` across Modules 1–5.
  - Specifically, `site/modules/module-03-benchmark-lab/lesson-08-plan-it-then-wrap-it.qmd` has `Review (5 min)` + `Teach (15 min)` + `Predict, Then Step (15 min)` + `Investigate (15 min)` + `Make: Benchmark, Version 2 (20 min, then homework)` + `Check (5 min)` = **75 minutes** (not 55). Its only structural difference is omitting a separate `## Modify` section.
  - **The real clock bug Grok missed:** `site/modules/module-02-spec-checker/lesson-08-testing-with-a-test-plan.qmd` is the **only** lesson in the course whose `##` clocks do not sum to 75. Its headings sum to **70 minutes** (`5 + 15 + 10 + 15 + 10 + 10 + 5 = 70`).

### 2.2 `site/how-a-lesson-works.qmd` already has the fallback wording Grok tells Claude to add

- **What `audit.md` says (line 230):** *"The documents row still says Word/PDF planned. Either ship one template or say 'copy the instructions into a document for now.'"*
- **What is actually in the repo:** `site/how-a-lesson-works.qmd:181` already states: *"Downloadable **Word** documents (which also open in Google Docs) and **fillable PDFs** are planned for these parts. Until they arrive, students can use a Word or Google Docs copy of the instructions."* No copy patch is needed there.

### 2.3 The Module 6 `.pyc` file does not ship and is not tracked in Git

- **What `audit.md` says (line 109):** *"`site/modules/module-06-data-detective/examples/` has a `.pyc` file in the tree listing. Delete compiled leftovers; they should not ship."*
- **What is actually in the repo:** `site/modules/module-06-data-detective/examples/__pycache__/l04_folder_tools.cpython-311.pyc` is:
  1. **Ignored by Git** (`.gitignore` already lists `__pycache__/`), so `git ls-files` shows zero `.pyc` files tracked; and
  2. **Excluded from `docs/`** (`site/_quarto.yml` copies only `modules/*/examples/*.py` and `*.html`), so `docs/` has zero `.pyc` files.
- Deleting the local `__pycache__` folder is harmless housekeeping, not a shipping defect.

### 2.4 The inverted "Next / Then ... before" World ordering affects Modules 2–6, not just Module 6

- **What `audit.md` says (line 54):** Flags only `site/modules/module-06-data-detective/index.qmd` (*"How Module 6 Fits: Next is Module 7; Then is World Where Next? before Module 7"*).
- **What is actually in the repo:** The **exact same** inverted ordering appears in **all five** modules that precede a World lesson:
  - `site/modules/module-02-spec-checker/index.qmd:220–221`
  - `site/modules/module-03-benchmark-lab/index.qmd:207–208`
  - `site/modules/module-04-passwords-and-secret-messages/index.qmd:219–220`
  - `site/modules/module-05-on-the-network/index.qmd:208–209`
  - `site/modules/module-06-data-detective/index.qmd:223–224`
- Furthermore, `site/modules/computer-science-in-the-world/index.qmd:30` explicitly says *"and each module's overview points to it under **Then**."* If Claude fixes only Module 6 (or changes the label away from **Then** without updating the World overview), it creates a new inconsistency across Modules 2–6 and World.

### 2.5 Minor overstatements and misquotes in `audit.md`

1. **`site/about.qmd:26` ("one library"):** Grok treats *"Module 1 uses only one library until students are comfortable with it"* as false because Lessons 5–6 introduce `sys` and `os`. In plain English, *"until students are comfortable with it"* already implies other libraries arrive later; adding *"Lessons 1–4 stay with `platform`"* is a clarity tweak, not a truthfulness fix.
2. **`site/modules/module-07-software-project/project-templates.qmd`:** Grok calls the templates *"ASCII blocks in `` ```text `` fences"* (line 179). In fact, **3 of the 8 templates** (3. Gantt Chart, 4. Test Plan, 8. Demonstration Feedback) are already Markdown tables; only 5 of 8 (1, 2, 5, 6, 7) use `text` fences.
3. **Module 6 USB/home path (`audit.md:93`):** Grok quotes `part = "downloads"` as the Make's "one line". That variable name does not exist anywhere in Module 6's files. The real pattern is `l01_file_details.py` (`home = os.path.expanduser("~")` + `folder = os.path.join(home, "ics3u", "sample-folder", "downloads")`), Lesson 1 Make item 1 (asking for one line near the top to switch between `downloads`, `music`, `projects`), and Lesson 1 Teacher Notes (`line 322`) telling USB users to edit `folder =`. The practical risk for USB/network-drive students is real, just misquoted.
4. **Module 4 score out of 5 vs 6 (`audit.md:97`):** Lesson 6's Modify step 3 (`lesson-06-password-strength-checker.qmd:124`) *already* has students add a sixth point for a small letter. The remaining gap is only noting that 5→6 change explicitly on `assignment.qmd` (and `tasks.md:190` already flagged this for author review).
5. **Module 1 Practising the Basics (`audit.md:49`):** Grok says it *"describes a Skill Builder as if it exists, then says it is not ready."* More precisely, `module-01-about-this-computer/index.qmd:189` puts `(Planned)` on the **entire section heading** (`## Practising the Basics (Planned)`), even though both Quick Builds are finished, whereas Modules 2–6 put `(planned)` only on the Skill Builder bullet.

---

## 3. Real Issues & Stale Copy That `audit.md` Missed

These verified issues exist in the repository right now and should be added to the fix list.

### 3.1 Module 7 Skill Builder: code/heading mismatch, duplicated key errors, and mismatched YAML tags

- **Broken promise in Item 4 (`sb_04.py`):** `site/modules/module-07-software-project/skill-builder.qmd:31` heads Item 4: *"4. Functions: parameters, `return`, and what a function with no `return` gives back"*. Yet **both** functions in `site/modules/module-07-software-project/examples/sb_04.py` (`report()` and `total()`) have explicit `return` statements; `None` is never demonstrated. Either fix `sb_04.py` (and rebuild notebooks + update `skill-builder-answers.md`) or update the heading.
- **Answer key duplicates the wrong module labels:** `answer-keys/module-07-software-project/skill-builder-answers.md:7–11` repeats the exact same mislabelled *Module* column for Items 2–5 (`Module 1`, `Module 2`, `Module 3`, `Module 5`). Fixing `skill-builder.qmd` alone will put the site and its answer key out of sync.
- **Item 1 (`sb_01.py`) & YAML tags:** `sb_01.py` is labelled Module 1 but uses `//` and `%` (taught in Module 2 Lesson 2). And `skill-builder.qmd:6` sets `expectations: [A1.1, A1.2, A1.3, A2.1, A2.2, A3.1, A4.1, B3.1, C2.1]` — tagging `C2.1` (OS file organization, absent from all 12 programs) while omitting `A1.5`, `A1.6`, `A3.2`, and `A4.4`.
- **Item 12 (`sb_12.py`) prompt wording:** `middle([])` raises an `IndexError`, which is good edge-case testing, but line 81 asks *"What does it print? Write every line."* without hinting that a program may stop with an error.

### 3.2 Module 2 Lesson 8 clock math (70 min instead of 75 min)

- `site/modules/module-02-spec-checker/lesson-08-testing-with-a-test-plan.qmd`: headings total `5 + 15 + 10 + 15 + 10 + 10 + 5 = 70 min`. Add 5 minutes to the appropriate stage (likely Investigate or Make) so all 75 lessons truly total 75 minutes.

### 3.3 Internal repository/task-list leaks on published public pages (2 places)

Public teacher-facing pages currently reference internal repo workflow notes that readers on the website cannot see:

1. `site/modules/module-07-software-project/index.qmd:224`: *"It makes no `.pdf` or `.jpg` files; **see the author's open task about adding them.**"*
2. `site/modules/module-05-on-the-network/lesson-07-downloading-a-web-page.qmd:190`: *"Its `--download` option isn't built yet **(see the task list)**; until then, `l07_download_speed.py` is the program to read."*

### 3.4 False cross-module and toolkit-thread claims

Several sentences on `scope-and-sequence.qmd` and module overviews still describe an earlier design that changed when Modules 4–6 were actually built:

- **Toolkit imports (`scope-and-sequence.qmd:62, 71` and `module-06-data-detective/index.qmd:197`):**
  - `scope-and-sequence.qmd:62` says *"From Module 4 on, toolkit files import functions from each other."*
  - `scope-and-sequence.qmd:71` says *"`folder_detective.py` and `backup.py`, which also analyze the Module 5 log."*
  - `module-06-data-detective/index.qmd:197` says *"`folder_detective.py` and `backup.py`, which import from the student's earlier toolkit files."*
  - **Actual code** (checked in `m06_folder_detective_skeleton.py` and `answer-keys/module-05` & `module-06/solutions/`): `network_check.py`, `folder_detective.py`, and `backup.py` import **only standard-library modules**. Only Module 4 (`password_app.py` → `password_tools.py`) imports a student module, and the Module 5 log is analysed in Module 6 Lesson 6, not inside `folder_detective.py` or `backup.py`.
- **`make_sample_folder.py` in Module 5 (`scope-and-sequence.qmd:85`):** Still says *"Used in Modules 1, 5 (reading its download code), 6, and 7"*, even though `--download` was never built and Module 5 Lesson 7 reads `l07_download_speed.py` instead.
- **Module 4 reusing Module 3's benchmark (`scope-and-sequence.qmd:133` and `module-03-benchmark-lab/index.qmd:184, 207`):** Still say Module 4's crack-time estimator reuses `benchmark.py` from Module 3, whereas Module 4 Lesson 7 replaced that with a PIN guess-speed program (as Module 4's own overview already reflects).

### 3.5 Additional stale or overclaiming public copy

- `site/index.qmd:152`: *"Every lesson comes with a lesson plan, slides, and a practice page"* — false for all 11 Module 7 lessons (no Practice page) and the 6 module review lessons.
- `site/scope-and-sequence.qmd:89`: *"Each module's overview page has its **planned lessons**, anchor programs, and assignment."* — Modules 1–7 now have built lessons, not planned lessons.
- `site/about.qmd:53`: *"**Runnable code on every page.**"* — overstates (not on intro/overview pages or local-only network programs).
- `site/about.qmd:18`, `site/how-a-lesson-works.qmd:115`, and `README.md:3`: `about.qmd` and `README.md` promise **worksheets** (and `README.md` promises **readings**) in addition to quizzes; `how-a-lesson-works.qmd:115` also mentions *"quiz answers"*.
- `site/before-you-begin.qmd:75`: *"Module 6's programs only read files, never delete them."* — slightly imprecise; Lesson 5's backup writes new `.zip` archives into `ics3u/backups` (never modifies or deletes the sample folder).
- `site/modules/module-07-software-project/index.qmd:235`: Previous/Next bar omits `[Lesson 1 plan →](lesson-01-the-software-development-life-cycle.qmd)`, unlike Modules 1–6.
- `site/modules/module-02-spec-checker/index.qmd:195`: Says assignment *"Started in Lesson 9"*, while `module-02-spec-checker/assignment.qmd:14` says *"Part A after Lesson 7... Part C after Lesson 8"*.

### 3.6 Spiral table inconsistency in Module 3 ("Writing functions")

- `audit.md` (line 55) recommends changing Module 1's **Input** and **Arithmetic** from `M` to `W` because students write `input()` and a receipt.
- By the exact same standard, **Writing functions** in Module 3 is still marked `M` in **both** `site/scope-and-sequence.qmd:52` and the home page mini-table (`site/index.qmd:114`), even though `scope-and-sequence.qmd:123`, Module 3 Lesson 8 (`Make: Benchmark, Version 2`), and the Module 3 assignment explicitly have students **write** functions with `def` and `return`. Both rows should be decided together.

### 3.7 Unmentioned technical risk: Module 6 `{pyodide}` Modify cells never verified in Chromium

- `tasks.md` (lines 33, 114) explicitly flags an unresolved verification failure: *"Module 6: the runnable `{pyodide}` Modify cells in Chromium (my test found no Run buttons)."*
- Inspection confirms the built HTML (`docs/modules/module-06-data-detective/practice.html`, `lesson-01-whats-in-this-folder.html`) **does** include `pyodide` blocks and `live-runtime` scripts (matching Module 1's structure), so the earlier automated check may simply have hit a selector or load-timing issue — or a runtime error in Module 6's pages. Either way, this belongs on the priority risk list until verified in a real browser.

### 3.8 Minor Canadian spelling drift

- `audit.md` (line 267) reports *"Canadian spelling: Held in the pages sampled."* Prose is clean on `colour`, `centre`, `practise`/`practice`, and has zero `color`/`behavior`/`gray` hits.
- One minor inconsistency: `site/` mixes `licence` (noun, 2×: `scope-and-sequence.qmd:85`, `module-05/index.qmd:202`) with `license` (6×, mostly proper-noun "MIT License", which is fine, plus `MIT licensed` as a verb in `about.qmd:12`, also standard Canadian). It also uses `analyze` (6× vs 0 `analyse`) — acceptable under Canadian Oxford `-ize` conventions, though worth keeping consistent if the author prefers `analyse`.

### 3.9 Stale housekeeping line in `tasks.md`

- `tasks.md:10` still says *"Module 7 is uncommitted"*, whereas `git log` shows commit `d1cff6e` (*"Build Module 7 and add a Fit to screen button to slide decks"*) is already committed. Only `audit.md` and `prompts.md` are currently modified.

---

## 4. Critique of `audit.md`'s Instructions to Claude Code & Recommendations

### 4.1 Governance and approval conflicts with `AGENTS.md` and `tasks.md`

`audit.md` opens with *"For Claude Code: This file replaces the 10–11 December incremental audits as the fix list"* and queues a bundle under **This week** that mixes undisputed bug fixes with **author-preference and structural/visual decisions**:

1. **Moving `☕ Buy me a coffee` out of the navbar (`audit.md:236, 306`):** The author deliberately placed this link in the navbar (`_quarto.yml:69–70`), on the home page (`index.qmd:224`), and on `about.qmd:92`. Removing it from the navbar is a personal/editorial preference, not a cleanup bug. Claude should **not** move it without the author's explicit yes.
2. **Batching visual redesigns (`audit.md:306`):** `tasks.md:46` sets an explicit rule for the visual design pass: ***"one item at a time: build one, author reviews, then pick the next."*** Bundling `project-templates.qmd` form conversion, Practice sticky mini-nav, navbar changes, and copy edits into a single "This week" sweep contradicts `tasks.md` and `AGENTS.md` (*"get approval before substantial or structural changes"*).
3. **Retiring vs keeping quizzes and per-module Skill Builders:** Deciding whether to delete quizzes/Skill Builders from public pages or label them `(planned)` is a curriculum/product decision for Peter, not a unilateral edit for Claude.
4. **Home page `Start Lesson 1` button (`audit.md:136, 279`):** Switching it from the Lesson 1 plan to the slides (or adding a second hero button) changes a reviewed home-page design (`tasks.md:50, 54`) and should be confirmed first.

### 4.2 Missing post-edit build and sync checklist for Claude Code

`audit.md` mentions `scripts/build_coverage.py` once (line 44), but omits required maintenance steps from `AGENTS.md` and `site/README.md`:

- Run `python3 scripts/build_notebooks.py` if any example program (such as `sb_04.py`) changes.
- Run `python3 scripts/build_coverage.py` after changing boilerplate or expectation tags (e.g. `A4.2`).
- Run `quarto render site` (only after confirming `quarto preview site` is not running, per `tasks.md:11`) so `docs/` stays in sync.
- Run `scripts/make_lesson_tour.py` if any Lesson 1 plan, slide, stepper, or Practice layout changes.
- Keep `answer-keys/` synchronized with site edits (starting with `skill-builder-answers.md`).
- Record any durable changes in `decisions.md` and update `tasks.md`.

### 4.3 Evaluation of the "Textbook look" recommendations (`audit.md:189–249`)

- **Strong diagnosis:** Describing the site as *"a strong teacher website... less textbook"* and naming `site/course-folder.qmd` as the visual gold standard is accurate and useful. Keeping Quarto + Bootstrap and leaving lesson plans as clean scripts (not over-illustrated) is the right restraint.
- **High-value visual picks:** Adding **Computer Science in the World** as an 8th panel on `site/index.qmd` (currently invisible on the home page despite representing 6 hours and 7 expectations), turning the 5 ` ```text ` blocks in `project-templates.qmd` into clean copyable tables/forms, and adding a sticky `After Lesson N` jump nav to the long Practice pages are genuinely high-leverage improvements.
- **Scope creep risk:** Asking for custom chapter-opener diagrams across all 7 module overviews, plus a course map graphic, World timeline, Before You Begin graphic, About spiral figure, and Module 7 Gantt graphic is a **substantial illustration project**, not light polish. If Claude builds those quickly in Mermaid or inline SVG without one-by-one author review, the site risks visual clutter that undermines its current clean aesthetic. Treat graphics strictly under `tasks.md`'s one-at-a-time review cadence.

---

## 5. Revised, Actionable Fix Plan (Superseding `audit.md`'s Ordering)

### Tier 1 — Safe, undisputed fixes Claude Code can run after a quick thumbs-up

1. **Module 7 teacher banners:** Update line 10 of all 11 Module 7 lesson plans (`lesson-01`–`lesson-11`) to remove the nonexistent Practice page reference.
2. **Module 7 Skill Builder + answer key:** Fix the *From Module N* labels in **both** `site/modules/module-07-software-project/skill-builder.qmd` and `answer-keys/module-07-software-project/skill-builder-answers.md`; resolve the `sb_04.py` heading-vs-code mismatch (and rebuild notebooks if `sb_04.py` changes); fix `skill-builder.qmd`'s YAML `expectations:` (drop `C2.1`, add `A1.5`, `A1.6`, `A3.2`, `A4.4`); note in Item 12 that a program may end with an error.
3. **Module 2 Lesson 8 clock:** Fix the 70-minute sum in `site/modules/module-02-spec-checker/lesson-08-testing-with-a-test-plan.qmd` so all 75 lessons total 75 minutes.
4. **Remove internal process leaks:** Clean up `site/modules/module-07-software-project/index.qmd:224` (*"see the author's open task"*) and `site/modules/module-05-on-the-network/lesson-07-downloading-a-web-page.qmd:190` (*"see the task list"*).
5. **Fix verified stale/false copy across intro and overview pages:**
   - `site/scope-and-sequence.qmd`: drop **Draft**; align M5 (`+A4.1, A4.4`) and M6 (`+A3.1, A4.1`) expectation lists; fix `make_sample_folder.py` Module 5 download-code claim (`L85`), Module 4 benchmark reuse claim (`L133`), toolkit-import and Module 5 log claims (`L62, L71`), *"planned lessons"* (`L89`), and coverage paragraph (`L182`).
   - `site/modules/module-03-benchmark-lab/index.qmd`: remove stale claims that `benchmark.py` is reused in Module 4 (`L184, L207`).
   - `site/modules/module-06-data-detective/index.qmd`: remove stale claim that `folder_detective.py` and `backup.py` import from earlier toolkit files (`L197`).
   - `site/modules/module-01-about-this-computer/index.qmd`: remove `(Planned)` from `## Practising the Basics` heading (`L189`), mark only Skill Builder `(planned)`, and add staged assignment timing to match Modules 2–6.
   - `site/modules/module-02-spec-checker/index.qmd`: align assignment start timing (`L195`) with `assignment.qmd` (Parts A/C start in Lessons 7–8).
   - `site/modules/module-02` through `module-06` overviews + `computer-science-in-the-world/index.qmd:30`: fix the inverted **Next / Then** World ordering consistently across all five modules and update the World overview's cross-reference to match.
   - `site/modules/module-07-software-project/index.qmd`: add `[Lesson 1 plan →]` to Previous and Next (`L235`).
   - `site/about.qmd`: update *"The course is being written module by module"* (`L81`), soften *"Runnable code on every page"* (`L53`), and optionally clarify *"Lessons 1–4 use only `platform`"* (`L26`).
   - `site/index.qmd`: remove *"See the Scope and Sequence for the full plan of all seven modules"* (`L1481`) and qualify *"Every lesson comes with a lesson plan, slides, and a practice page"* (`L152`) for Module 7 / review lessons.
   - `site/before-you-begin.qmd:75`: clarify that Module 6 programs never modify or delete the sample folder (Lesson 5 writes only new backup zips).
   - `scripts/build_coverage.py`: update the generated boilerplate (`L193–195`) so it reflects that only World is still planned, then run `python3 scripts/build_coverage.py`.
6. **Clarify minor student/teacher traps:** Module 4 `assignment.qmd` 5-vs-6 score note; Module 5 Practice Lessons 8–9 note; Module 6 USB/home path note (referring to the actual `expanduser("~")` / `folder =` pattern).
7. **Build, verify, and sync tracking:** Run `build_coverage.py`, `build_notebooks.py` (if any `.py` changed), `quarto render site`, and update `tasks.md` (including closing the already-committed Module 7 housekeeping item).

### Tier 2 — Decisions for Peter before Claude acts

1. **Quizzes & per-module Skill Builders:** Keep them marked `(planned)` on `scope-and-sequence.qmd`, `about.qmd`, `README.md`, `how-a-lesson-works.qmd`, and M1–M6 overviews, or formally retire them in favour of Practice + Quick Builds + the Module 7 exam-review Skill Builder?
2. **Navbar `☕ Buy me a coffee`:** Keep in the navbar or move to footer/About?
3. **Home `Start Lesson 1` button:** Keep pointing to the Lesson 1 plan, add a Slides button, or switch?
4. **Spiral table upgrades:** Change **both** Module 1 (Input & Arithmetic) and Module 3 (Writing functions) from `M` to `W` (and update `site/index.qmd`'s mini-table)?
5. **`A4.2` tagging:** Add `A4.2` to lessons in Modules 2–6 that explicitly require naming/commenting/indentation, or keep it only where conventions are explicitly taught?
6. **`lab-power-readings.csv`:** Rename the generated file or generate real wattage rows? (Already open in `tasks.md`.)
7. **Visual / textbook polish:** Choose **one** visual item at a time (`project-templates.qmd` tables, Practice sticky jump nav, 8th World panel on Home, or Course Map graphic) and review each before building the next.

### Tier 3 — Next major build & verification

- **Verify Module 6 `{pyodide}` Modify cells in Chromium** (`tasks.md:33, 114`) so we know whether the earlier "no Run buttons" result was a test quirk or a real bug.
- **Build Computer Science in the World** (agreeing with `audit.md`: highest-value unwritten content, closing the final 7 of 57 expectations and 6 of 110 hours), starting with *Who Builds Computers?* after Module 2.
