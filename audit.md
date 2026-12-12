# ICS3U course audit (full course)

**Date:** 11 December 2026  
**Auditor:** Grok, as a pedagogical expert and as a teacher opening the site for the first time  
**Scope:** Introductory pages, home, Modules 1–7 (overviews, lesson-plan structure and clocks, practice, Quick Builds, assignments, Module 7 project and Skill Builder), Computer Science in the World, Scope and Sequence, Expectation Coverage, answer-key inventory.  
**Out of scope:** Re-running every program and every Chromium stepper; author review of live pages after a push (still Peter’s job).

**Sources:** Quarto source under `site/` and teacher-only files under `answer-keys/`. This is a materials review, not a live-site crawl.

**For Claude Code:** This file replaces the 10–11 December incremental audits as the fix list. Work **honesty and stale copy first**, then **copy-paste defects**, then **visual/textbook polish**. Do not rewrite teacher prompts, authentic sample output, or the read-before-write sequence in order to “improve” them. The section [Do not dilute](#do-not-dilute) is a stop list.

---

## Verdict

Modules 1–7 are a finished, teachable year of programming. A Sunday-night teacher can walk from Lesson 1 through the Module 7 presentation with 75 lesson plans, matching slides, practice, two Quick Builds per programming module, assignments, tests in `answer-keys/`, and a class-then-individual project. That is rare, and it still matches the course’s own promises about reading before writing.

The public year plan is not finished. **Computer Science in the World is still a planned table.** Seven of 57 expectations (the D2/D3 career and research codes) live only there. **Per-module Skill Builders and quizzes do not exist.** The one Skill Builder is a twelve-program exam review in Module 7. Scope and Sequence still says each module *has* those pages, and still wears a **Draft** badge. About still says the course is “being written module by module.”

Pedagogy across the seven modules is coherent and unusually well executed. The remaining work is honesty of the public plan, a handful of copy-paste defects, and a visual pass so student-facing pages read like a textbook rather than a dashboard of buttons.

---

## How Claude should use this file

1. **Honesty pass** (hours, high trust, low risk). Files and sentences are named below.
2. **Defects** (Module 7 banners, Skill Builder module labels, `lab-power-readings.csv`, How Module 6 Fits).
3. **Textbook polish** ([Pages to spruce](#pages-to-spruce-textbook-look)). One page or pattern at a time; stay on Quarto and Bootstrap; keep dark mode and alt text.
4. **New content** (World lessons, per-module Skill Builders, quizzes, `--download`, Word/PDF templates, course map) only when the author asks. Those are projects, not cleanup.

Do not bulk-rewrite labelled clocks to force every `##` heading to 75 minutes. Many Makes and Spot-the-problem blocks sit under `###` inside Investigate. 61 of 75 lesson plans already add to 75 at the `##` level.

---

## Honesty and stale copy (do these first)

These sentences tell a teacher the year is still a draft. They are now false, or they overclaim.

| What to change | Where |
|---|---|
| Drop **Draft.** The year is built. | `site/scope-and-sequence.qmd` (callout at the top) |
| “The course is being written module by module.” Write that Modules 1–7 are written and World is still planned. | `site/about.qmd` |
| “Module 1 uses only one library until students are comfortable with it.” Lessons 5–6 add `sys` and `os`. Say Lessons 1–4 stay with `platform`. | `site/about.qmd` |
| Coverage intro still talks about “modules still being written” and grey planned lessons. World is the only planned column. | `site/expectation-coverage.qmd` (regenerate via `scripts/build_coverage.py` after editing the generator’s boilerplate if it lives there) |
| “In modules still being planned…” in the coverage paragraph. | `site/scope-and-sequence.qmd` Expectation Coverage section |
| “Each module has a Skill Builder page.” One page exists, in Module 7. Write “will have” or “Practice carries retrieval until a Skill Builder exists; Module 7 has an exam-review Skill Builder.” | `site/scope-and-sequence.qmd` Practising the Basics |
| “Every idea also gets deliberate practice in each module’s Skill Builder.” | Same page, under The Spiral |
| “Until the Skill Builder is ready…” on six overviews. Point at Practice, and optionally at the Module 7 Skill Builder as exam review. | `site/modules/module-0{1-6}-*/index.qmd` |
| Module 1 Practising the Basics describes a Skill Builder as if it exists, then says it is not ready. | `site/modules/module-01-about-this-computer/index.qmd` |
| “Within each module: short quizzes…” There are none in `answer-keys/`. Remove quizzes from the public assessment overview, or add “planned.” | `site/scope-and-sequence.qmd` Assessment Overview |
| About and README still promise quizzes as if they ship with the site. | `site/about.qmd`, root `README.md` |
| Home still says “See the Scope and Sequence for the full plan of all seven modules” under seven Ready panels. | `site/index.qmd` (end of the Lessons section) |
| Navbar: “Computer Science in the World **(planned)**” is honest. Keep the word until lessons exist. | `site/_quarto.yml` |
| **How Module 6 Fits:** Next is Module 7; Then is World *Where Next?* *before* Module 7. Put World after Module 6 and before Module 7, in that order. | `site/modules/module-06-data-detective/index.qmd` |
| Spiral table: Input and arithmetic in Module 1 are **M**. Students write `input()` and a receipt. **W** is fairer. | `site/scope-and-sequence.qmd` and the home mini-table if you change the source of truth |
| Scope and Sequence Module 5 expectations omit A4.1 and A4.4, which the overview lists. Module 6 omits A3.1 and A4.1. Align the lists. | `site/scope-and-sequence.qmd` |

Coverage today: **50 of 57 taught**, 57 of 57 planned. The seven grey cells are World (D2.1 partly also in M4 L9 and M5 L9; D2.2, D2.3, D3.1–D3.5).

---

## Copy-paste and content defects

### Module 7 teacher banner

All eleven Module 7 lesson plans open with:

> Students work from the **slides**, the **code files and notebooks**, and the **practice** page.

This module has **no practice page**. The overview says so. Change the banner to slides, code files, and (from Lesson 4) **project templates**. Files: `site/modules/module-07-software-project/lesson-01-*.qmd` through `lesson-11-*.qmd` (plans, not slides).

### Skill Builder module labels

`site/modules/module-07-software-project/skill-builder.qmd` mislabels several programs:

| Item | Page says | Program actually is |
|---|---|---|
| 2 | From Module 1 | `if`/`elif` on disk percent — Module 2 |
| 3 | From Module 2 | `for` / `while` — Module 3 |
| 4 | From Module 3 | writing functions — Module 3 Lesson 8 / Module 4 |
| 5 | From Module 5 | insert / pop on a list of sizes — closer to Module 6 Top Ten |

Fix the *From Module N* lines. Do not change the programs unless a program is actually wrong.

The Skill Builder is twelve predict-then-step drills. The Scope and Sequence promised Parsons problems, fill-in-the-blank, and tiny writes. Either add a few of those later, or describe this page as exam-review tracing, not as the missing per-module Skill Builder.

### Sample folder: `lab-power-readings.csv`

The file in the generated sample folder is named like wattage data and holds **screen-time minutes**. Module 6 overview already warns teachers. Lesson 7 builds its own `lab_devices.csv`. Either rename the generated file (and every listing that copies that name) or generate real wattage rows. Author decision is still open in `tasks.md`; do not guess.

### USB / home path (Module 6)

Classroom programs join `os.path.expanduser("~")` with `ics3u/sample-folder`. The Make’s “one line” is often `part = "downloads"`, which still looks under home. USB and network-drive students need the **home / join** lines changed. Check Lesson 1 teacher notes and later Makes that copy the pattern.

### Module 4 score out of 5 vs 6

Lesson 6 prints a score out of 5. The assignment prints out of 6 (small-letter check). Tell students on the Lesson 6 plan and the assignment page that the extra point is that check.

### Module 5 practice Lessons 8 and 9

After Lesson 8 and After Lesson 9 have no **Spot the mistake**. Fine if the Make is the retrieval; say so on the practice page, or add one each.

### `--download`

Still unbuilt. Module 5 Lesson 7 already points at `l07_download_speed.py`. Do not mention `--download` in new student text until the flag exists.

### Housekeeping

`site/modules/module-06-data-detective/examples/` has a `.pyc` file in the tree listing. Delete compiled leftovers; they should not ship.

---

## What is built (inventory)

| Piece | Status |
|---|---|
| Modules 1–6 | Ready: lesson plans + slides, one practice page each, two Quick Builds, assignment, 60-mark test in `answer-keys/` |
| Module 7 | Ready: 11 lessons + slides, project, templates, Skill Builder, keys; **no** practice page, **no** module test (project is the 30%) |
| Home panels | All seven **Ready**, Module 1 open, 2–7 start closed |
| World | Planned overview only; navbar still says (planned) |
| Per-module Skill Builders | Missing (M1–M6) |
| Quizzes | Missing |
| Word / fillable PDF | Missing (called out on How a Lesson Works) |
| Final exam outline | Missing (`tasks.md`) |
| Sample-folder `--download` | Missing |
| Course map graphic | Missing (`tasks.md` visual item 6) |

Answer keys exist for every built lesson, practice, Quick Build, assignment, and test in Modules 1–6, plus Module 7 lesson answers, project marking, Skill Builder answers, and two sample solutions. Nothing on the site should link into that folder.

---

## Module notes (current, short)

### Introductory pages

**Home.** The hero still does the job: three `print` lines, OS switch, “same program, different computer.” Card 3 **Start Lesson 1** still opens the *lesson plan*. That is correct for Sunday prep and still the wrong click five minutes before the bell. A second button for slides, or “Start Lesson 1” → slides with “read the plan first” in smaller type, would help.

Seven Ready accordions are a catalogue, not a chapter list. There is no World panel. The leftover “full plan of all seven modules” line under the panels should go.

**Before You Begin.** Strong. The red box now says Modules 1–4 run with Python and persistent files; the whole course needs open computers. Keep that.

**How a Lesson Works.** Audience cards and the prediction-box write-up are the on-ramp. Documents for written work are still “planned.”

**Course folder.** The most textbook-like page on the site: OS tabs, explorer tree, naming rules, backup diagram. Use it as the visual standard for student pages.

**About.** Philosophy and citations are in good shape (Lister 12 authors is already listed). Stale “being written” and “one library” lines undercut it.

**Scope and Sequence.** The spiral table, toolkit thread, and 110-hour sum are the year on one page. **Draft** must come off. Skill Builder / quiz language must match the repo.

**Expectation Coverage.** Useful for a department head. It still looks like a spreadsheet. 50/57 is honest if World stays planned.

### Modules 1–5

The December 10–11 reviews still hold: read-before-write, authentic hardware/network output, teacher prompts, keys off the site. Recurring nits that are still true:

- A4.2 (conventions) is tagged on Module 1 Lesson 4 and Module 7 Lessons 7 and 9. Modules 2–6 already require names, comments, and indentation. Tag the lessons that actually enforce it, or the coverage chart will keep looking thin.
- Practice is one long page per module. Fine for the author; clumsy for LMS links and for a student on a phone.
- Skill Builder vapour on every overview.
- Author-review checklists in `tasks.md` are still open. This audit is not that pass.

Module 3 Lesson 8’s top-level `##` clocks add to 55 (Modify/Make sit in subsections or homework). Use the reaction skeleton in class; do not invent a new 75-minute rewrite unless the author asks.

Module 5 still needs IT before the unit, localhost as the Lesson 8 default, and no projected real addresses.

### Module 6 — Data Detective

A complete 11-lesson unit plus Folder Detective, two Quick Builds, and a test. Lists, sorted insert, hashes for backup, CSV from the Module 5 log, lab kWh, e-waste, screen time, edge-case tests. Read-only / dry-run is the right safety story.

Lesson 1 practice now includes Modify (it did not in the first experiment). Keep that pattern.

Ontario rate `RATE = 0.12` is labelled as an example; teachers look up the current price. Screen-time files are made up. Both are the right call.

`lab-power-readings.csv` remains a naming trap. Listings copied into steppers will keep that name until the generator changes.

### Module 7 — Software Development Project

The structure is right: three periods of Lab Health Check together, then a real user, specification, design, test plan first, three work periods with status reports, test-and-fix, two-minute demo. Downloads Organizer as a dry-run exemplar matches Module 6’s safety habit.

Project templates are ASCII blocks in ` ```text ` fences. They work. They do not look like a textbook or a handout. See [Pages to spruce](#pages-to-spruce-textbook-look).

Spare 2–3 periods are acknowledged in teacher notes (project time, second presentation, exam review). Author decides. No final-exam outline exists.

### Computer Science in the World

Still the hole in the 110 hours. Five hour-long lessons plus a staged report are planned between Modules 2–6. A teacher who finishes Module 2 on Friday has nowhere to go on Monday for D3.1/D3.5 except this table. **This is the highest-value unwritten content**, ahead of per-module Skill Builders, if the goal is curriculum completeness.

---

## Pages to spruce (textbook look)

The site is a strong **teacher website**: teal accent, Cosmo, cards, pill tabs, lesson-row buttons. A textbook is quieter: chapter openers, figures with captions, numbered exercises, forms that look like forms, less dashboard chrome.

Stay with Quarto and Bootstrap. Do not add a new framework. Prefer one figure that teaches over a row of icons.

### Highest visual payoff

1. **`site/modules/computer-science-in-the-world/index.qmd`**  
   A planned table on an otherwise finished site reads as unfinished. Until the lessons exist, give this page a short chapter-opener (what the strand is, when each hour sits, a simple year timeline) so it does not look like a leftover.

2. **`site/scope-and-sequence.qmd`**  
   Drop Draft. Add the missing **course map** (visual item 6 in `tasks.md`): seven modules plus World as a spiral or a path, linking to overviews. The glance table can stay; it should not be the only picture of the year.

3. **`site/index.qmd` Lessons section**  
   Seven identical accordions are a control panel. After a course map exists, these panels can stay as the jump list. Add World as an eighth panel (Planned is honest). Remove the “full plan of all seven modules” line.

4. **Module overviews (`*/index.qmd`)**  
   Each one is Big idea → button grid → anchors. Add a short **chapter opener** above the grid: one diagram or captioned figure (toolkit growth, a folder listing, a Gantt, a packet path) and two or three sentences a department head could photocopy. The lesson rows can stay.

5. **`site/modules/module-07-software-project/project-templates.qmd`**  
   Replace ` ```text ` forms with HTML or Markdown tables students can copy into Docs/Word: labelled fields, print CSS, a filled miniature example in a callout. This is the page that should look most like a professional handout.

6. **Practice pages (`*/practice.qmd`)**  
   Six 400–500 line workbooks with no mini-nav. Add a sticky list of After Lesson N links at the top (the “split later” decision can wait). Number exercises like a textbook (6.3.1 Read, 6.3.2 Spot, 6.3.3 Modify). A one-line “You will need…” under each lesson heading helps.

7. **`site/modules/module-07-software-project/skill-builder.qmd`**  
   Twelve identical steppers. Group by module with a heading and one sentence of “what this is retrieving.” Fix the From Module labels (above). A short “How to use this page” at the top (notebook, no peeking, then After the Twelve) would read like a review chapter.

### Medium payoff

8. **`site/about.qmd`**  
   After the stale sentences go, it is already close to a preface. A small spiral figure (same data as the home mini-table) would make it feel like the front of a book.

9. **`site/expectation-coverage.qmd`**  
   Keep the table. Add a two-sentence strand intro (A programming, B software development, C computers, D World) so a principal is not dropped into a grid.

10. **Assignment pages**  
    Strong content, long tables. Print stylesheet, a “What you hand in” box at the top, staged dates on the **module overview** as well as the assignment (Module 1 still hides dates on the assignment only).

11. **`site/how-a-lesson-works.qmd`**  
    Already carded. The documents row still says Word/PDF planned. Either ship one template or say “copy the instructions into a document for now.”

12. **Slides (`site/slides.css`)**  
    Shared teal theme exists. Optional: grey table-header rule, less inline-code tint (`tasks.md`). Tall steppers still overlap the footer until Fit to screen (Module 1 Lessons 4–5 known). Module 7 Gantt is an HTML table of blocks; a simple bar graphic on the slide would photograph like a textbook figure.

13. **Navbar**  
    `☕ Buy me a coffee` is fine on About or the footer. On every academic page it fights “textbook.” Move it.

14. **`site/before-you-begin.qmd`**  
    Content is excellent. A simple three-column “standalone / opened-up lab / Pi” graphic would match the course-folder page’s standard.

### Lower payoff / later

15. One practice page per lesson (already on the Later list).  
16. Skip link and wide tables on phones (accessibility Later list).  
17. Icon follow-ups on Predict sections (`tasks.md` visual #3).  
18. Dressing every lesson plan with graphics. Lesson plans are *scripts*; put figures on **slides** and on **student** pages first.

**Gold standard on this site:** [Set Up Your Course Folder](site/course-folder.qmd) and the home hero. Match that density of figure + caption, not more Bootstrap cards.

---

## Pedagogy year-wide

| Rule | Status |
|---|---|
| Read before write | Held in lessons, practice, assignments, tests, and the Module 7 Skill Builder. |
| Start deep | Held from Lesson 1 through Folder Detective and Lab Health Check. |
| Spiral, not silos | Held. Functions written in M4, lists written in M5, list algorithms in M6, design in M7. |
| Teacher prompts at first use | Held on plans; speaker notes on slides. |
| PRIMM + Review + Check | Held; most `##` clocks add to 75. |
| Skill Builder per module | **One exam-review page in M7.** Practice and exit tickets carry the rest. |
| Two Quick Builds | Held in Modules 1–6. Module 7 uses status reports instead (stated). |
| Work period before the test | Held in Modules 1–6. |
| Toolkit thread | Held through `folder_detective.py` / `backup.py` and Lab Health Check. |
| Open computers | Named on Before You Begin, Module 5, and Module 6. |
| No answer keys on the site | Held. |
| Canadian spelling | Held in the pages sampled. |
| World between modules | Planned only. Hours still count 6 toward 110. |

A4.2 under-tagging is the main coverage-chart trust issue inside built modules.

---

## First-time teacher risks (priority order)

1. **World is unwritten.** D-strand hours are in the 110. Skipping them “to catch up” drops D2/D3.
2. **Module 5 needs IT before the unit.** Sockets, DNS, student servers. Localhost is the Lesson 8 default.
3. **Module 6 needs files that persist** and security software that will not quarantine a 156-file scan and zip.
4. **Start Lesson 1 opens the plan.** Have slides one click from the hero if you can.
5. **Two (sometimes three) files at hand-in**, plus a toolkit copy. Name them on each overview.
6. **Module 4: never a real password.** Repeat the day the assignment opens. Score is out of 5 in class, 6 on the assignment.
7. **Module 7: approve the user and cut scope in Lesson 4.** The “must not” / “not required” lists are the tool.
8. **Skill Builders and quizzes are advertised and mostly absent.** Teachers will search. Honest copy first; then either build Module 1’s Skill Builder as the template or stop promising one per module.
9. **No final exam outline.** Growing Success 30% is project + exam; only the project exists.
10. **Author review** of live pages is still open for every module. Walk the projector and one student machine before you call a module done.

---

## Do not dilute

- Reading before writing as the first student action.
- Lock / compare / copy on the step-through box.
- Teacher prompts in the teacher’s voice at first use.
- Authentic output that depends on where the code runs.
- OS tabs that remember the choice.
- Sample folder, not personal files; dry run, not delete.
- Made-up sample output for real host names and addresses.
- Keys off the website, folder named in plain text.
- Lab Health Check as a contract of three parallel lists.
- Downloads Organizer as a dry run.

---

## Suggested order of work (for the author + Claude)

**This week (cleanup, then the site looks finished):** honesty table; Module 7 banners; Skill Builder labels; How Module 6 Fits; coffee link to footer; Scope and Sequence Draft off; About “being written”; coverage boilerplate; project templates as real forms; practice mini-nav on Module 1 (then copy the pattern).

**Next content (curriculum completeness):** Computer Science in the World, starting with *Who Builds Computers?* after Module 2 so the first gap in the year is filled.

**Then:** Module 1 Skill Builder as the template (or officially retire per-module Skill Builders and describe Practice + M7 review). Quizzes only if Growing Success still needs them after two Quick Builds + assignment + test.

**Visual, one at a time:** course map → World opener → module overview chapter figures → assignment “what you hand in” boxes.

---

## Method notes

Reviewed in source, 11 December 2026: home (hero, how-it-works, all seven module panels); About; Before You Begin; How a Lesson Works; Scope and Sequence; Expectation Coverage header and D-strand rows (50/57); Course folder (known from earlier pass); all seven module overviews; World overview; Module 6 practice opening and Modify; Module 7 Skill Builder and all twelve `sb_*.py` attributions; Module 7 project templates and assignment header; Module 7 Lessons 1–3 and 7 banners and At a Glance; labelled `## (N min)` clocks on all 75 lesson plans; A4.2 tags; mermaid/figure inventory; `site/images/`; navbar; `tasks.md` current focus; answer-key directory listing.

Not reviewed in this pass: line-by-line reread of every Module 1–5 lesson (those reviews from 10–11 December still apply); live Chromium of 75 slide decks; re-running example programs; dark-mode screenshots; Callysto/Colab links after push.
