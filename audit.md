# ICS3U course audit

**Date:** 10 December 2026  
**Auditor:** Grok, as a pedagogical expert and as a teacher opening the site for the first time  
**Scope:** All introductory pages, every Module 1 lesson (plans, slides, practice, Quick Builds, assignment, test and answer keys), and the *plan* for Modules 3–7 plus Computer Science in the World.  
**Out of scope:** Module 2 lesson details. That module is being written now. Its purpose, hours, and place in the spiral are taken only from the Scope and Sequence and from later modules pointing back to it.

**Sources:** Quarto source under `site/` and teacher-only files under `answer-keys/module-01-about-this-computer/`. This is a materials review, not a live-site crawl.

---

## Verdict

Module 1 is a finished, teachable course unit. A first-time teacher can walk into Lesson 1 tomorrow with a 75-minute script, projected slides that run the same programs, speaker notes, a tracing notebook routine, practice that starts with reading, two graded Quick Builds, a four-part assignment with a starter file, and a 60-mark test that is half code-reading. That is rare for a public teacher site, and it matches the course's own promises.

The year around it is still a plan. The introductory pages now tell an honest story about open computers, PRIMM, and the seven-module spiral. Skill Builders, quizzes, downloadable documents, and the World strand are still promised rather than built. A Sunday-night teacher can teach Module 1. They cannot yet see the rest of the semester as a stack of ready periods.

The pedagogy is coherent and unusually well executed. The remaining work is to keep later modules at this standard, and to close a handful of gaps where the site's own rules (Skill Builders, quizzes, expectation tagging, one-library claim) have drifted from what is actually on the page.

---

## What a first-time teacher actually does

### Home

The hero does the job the course exists to do: three labelled `print()` lines, a Windows / Mac / Raspberry Pi switch, and the line "same program, different computer, different answer." A visitor understands the course in ten seconds.

The 1–2–3 cards (Set up → Learn the routine → Teach) are the right on-ramp. Card 3, **Start Lesson 1**, still opens the *lesson plan*, not the slides. That is correct for a teacher preparing on Sunday. A teacher who clicks it five minutes before the bell, intending to project, lands on a long script with a "For teachers" banner. The slides button is in the info box; it is not the first click.

The lesson tour (plan, slides, step-through, practice) is the best new piece of introductory material. It shows the artifacts instead of describing them.

The module panels are honest: Module 1 is Ready; 2–7 are Planned. Planned panels currently hold only a one-line theme and an overview link. A department head scanning the home page still has to open Scope and Sequence to see that the year is 110 hours and that World lessons sit between modules.

Small wording nits on the same page:

- The hero says "three lines of Python"; Step 3 says "one line"; Lesson 1's Teach program is two executable lines plus `import`. Pick one story.
- The mini spiral table matches the full Scope and Sequence table. Good.

### Before You Begin

This is still the strongest setup page. The open-computers callout is blunt in a way boards need. The requirements table is something a teacher can print and take to IT. The checklist now includes the course folder, the tracing notebook, running `l01_computer_report.py` on both machines, and a backup plan for Colab/Callysto.

The page no longer wears expectation codes (C3.1 / D1.4). That earlier overclaim is gone.

The remaining first-timer snag is still the opening tone versus the later nuance. The red box says a typical lab will not run this course well. Further down, Modules 1–4 mostly still work if some rows stay blocked. A teacher with a locked lab may bounce before they reach that sentence. One line in the red box ("Modules 1–4 still run if files persist and Python is installed") would keep people reading.

### How a Lesson Works

This page now matches the classroom: two screens, **S** for speaker notes, tracing notebook versus Jupyter, what URLs to put in the LMS, lock/compare/copy on the prediction box, and a Handing In Work table.

Quick Builds exist in Module 1, so that row in the table is no longer vapour. Word and fillable PDF versions of longer written parts are still "planned." Until they arrive, the table should keep saying so (it does).

The cycle diagram is readable. The six audience cards (plan, slides, files, practice, assignment, answer keys) teach the architecture in one glance.

### Set Up Your Course Folder

A five-minute student page with OS tabs, a folder tree, naming rules, and a two-places backup diagram. This is the logistics lesson the course needed. It lives under Getting Started → For students, and Lesson 1's At a Glance points here before Make.

The tree already shows `toolkit/`, `sample-folder/`, and `backups/`. That is the right year-long picture. Students will not use two of those folders until Lessons 6 and later; the page says so.

### Scope and Sequence

The year is visible: 110 hours, reading-to-writing shift, spiral table, toolkit thread, assessment overview, Python notes for teachers. Marked **Draft**. That label is still fair.

The "build a game" leftover from an earlier audit is gone.

The Skill Builder paragraph still presents Skill Builders as something each module *has*. Only Module 1 is built, and its Skill Builder is still a planned bullet. Until the first Skill Builder page exists, this section overstates what a teacher will find.

Assessment overview promises "short quizzes" within each module. There are none in `answer-keys/` for Module 1.

### About

Clear philosophy, research citations, licence, feedback path (GitHub plus private form). The "What a Lesson Looks Like" section now points at the home-page tour.

One claim is now false:

> Module 1 uses only one library until students are comfortable with it.

Lessons 1–4 use `platform` only. Lesson 5 adds `sys`, Lesson 6 `os`, Lesson 7 `dis`, Lesson 8 `sys` again. The Scope and Sequence is accurate ("one library first… `sys` in Lesson 5 and `os` in Lesson 6"). Align the About sentence with that.

### Expectation Coverage

A generated 57-row chart, 15 of 57 taught in built lessons, 57 of 57 planned. This is the right artefact for a department head or a curriculum consultant.

The chart still does not show "assessed in" (assignment, Quick Builds, practice, test), which AGENTS.md asks for and `tasks.md` already flags.

---

## Module 1 as a unit

**Theme.** Ask the computer about itself. Every lesson earns its keep against that problem. Output, variables, types, paths, bytecode, RAM, `input()`, and errors all appear as tools for a report about *this* machine. That is start-deep done properly, not a theme stuck on after the constructs were chosen.

**Shape.** 11 lessons + a test period = 12 × 75 minutes = 15 hours. The arithmetic matches the Scope and Sequence. Quick Builds are homework after Lessons 3 and 5. The assignment is started early and finished in Lesson 11. There is no slack period. If Lesson 6's terminal work overruns, something else has to move to homework.

**Rhythm.** Lessons 2–10 use the same clock: Review 5, Teach 15, Predict 10, Investigate 20, Modify 10, Make 10, Check 5. Lesson 1 is the same total with a longer Predict (15) and a shorter Investigate (10). Lesson 11 is 25 + 5 + 40 + 5. Every plan adds to 75. That reliability is a gift to a first-time teacher.

**Audience split.** Plans are marked for teachers. Slides, practice, Quick Builds, and the assignment are marked for students. Exit tickets stay on the plan and the slides, not on student pages. Answer keys stay off the site and are named in plain text. This matches AGENTS.md.

**Slides.** Every deck has a path back to the plan, speaker notes, the shared teal theme, and an After class slide that links to practice. Investigate work is on the slides under concrete titles ("What the variables hold", "The clinic", "A first look at decisions") rather than a heading called Investigate. A teacher who only projects can still run the period. They still need the plan for timings and the full teacher prompts.

**Code.** Example programs are short enough to trace by hand. Practice and Make tasks stay inside the same world (banners, receipts, folders, specs). The starter file for the assignment is one file, renamed on download to `report_card.py`, with comment holes for every written answer. The earlier "three names at once" problem is fixed.

---

## Lesson by lesson

### Lesson 1 — Ask the Computer About Itself

The signature lesson. Warm-up guesses, two lines read aloud, a step-through of the four-line report, a three-place comparison, then Modify and Make on the classroom computer. The first-use prompt for the step-through box (lock, colours, compare, copy) is on both the plan and the slides.

A2.2 (sequence, selection, and repetition) is tagged here. Official wording is "use sequence, selection, and repetition control structures to create programming solutions." This lesson only uses sequence. Selection and repetition arrive as reading in Lesson 9. Keep C1.1 and A3.1; drop or qualify A2.2 on Lesson 1.

### Lesson 2 — Exploring the platform Library

`dir()`, the docs, variables, a variable that changes, two mistakes (`AttributeError` and missing parentheses). Make is now a real 10-minute stage (`my_report.py` with four functions). The previous audit's "Make if time allows" hole is closed.

**After the Lesson** still says students then start the Module 1 Assignment. The assignment page now schedules Parts A1, B (first version), and C after Lesson 2, with A2 and the rest of B after Lesson 9, and D after Lesson 8. That is a deliberate spiral, and it is a lot of unfinished assessed work hanging over nine further lessons. A first-time teacher may collect a half-built `report_card.py` too early, or lose track of who has started. One sentence on the Module 1 overview ("Assignment is opened after Lesson 2; only Parts A1 / B draft / C are due then") would make the pacing visible.

### Lesson 3 — Getting Output Right

Opens with a real system tool (`systeminfo` / `system_profiler` / `hostnamectl`), then `sep`, `end`, escapes, quotes, commas versus `+`, syntax versus logic errors. Make is the System Banner Quick Build. This is Practical First done well: the problem is "would you hand this report to someone?"

A2.1 is tagged. Official A2.1 is programs with *user input*, processing, and output. There is no `input()` yet. Processing and output are here; input is Lesson 9.

### Lesson 4 — Better Reports with f-strings

Keeps Lesson 3's promise: facts go inside the box once padding exists. The missing-`f` logic error and `NameError` as a run-time error are the right pair. Naming and comments (A4.2) live here and almost nowhere else in the module. That is thin for a professional-conventions expectation; the Quick Builds and assignment rubrics pick it up, which the coverage chart currently does not show.

Make is ungraded version 2 of the banner. Students who never finished version 1 will stall. The plan assumes the Lesson 3 Quick Build exists.

### Lesson 5 — Values and Types

`"8" + "8"` as 88 GB of RAM is the right deep example. `type()`, `/` giving a float, `0.1`-style binary error with `:.2f`, `int()`/`str()`, constants, two type mistakes (crash versus silent string repeat). Make is the Parts Receipt Quick Build with Ontario HST as a named constant.

This is where students *write* arithmetic. The spiral table lists Arithmetic in Module 1 as **M** (modify). The Quick Build is a write. Update the table, or keep the Quick Build as the write and mark it **W**.

### Lesson 6 — Where Do My Programs Live?

The densest period in the module: paths, `os.getcwd()`, editor anatomy, first terminal use, `make_sample_folder.py` (156 files, ~7 MB), `FileNotFoundError`, and starting the toolkit. The OS tabs for `cd` / `py` / `python3` are necessary and well done.

Ten minutes for "open a terminal, `cd`, run two programs, notice where `sample-folder` appeared" is optimistic on a first terminal day, especially on managed Windows. If one lesson in Module 1 will blow the clock, it is this one. Consider moving the sample-folder run to the last five minutes of Lesson 5's homework, or splitting "terminal + sample folder" from "toolkit + `folder_check.py`."

Make copies `report_card.py` into `toolkit/` "once the assignment works." Many students will not have a working assignment yet. The plan already hedges; the Make checklist could list only files that exist (`system_banner_v2.py`, `parts_receipt.py`).

### Lesson 7 — What Python Actually Runs

C3.3–C3.5 in one period: source versus machine code, compiler versus interpreter, bytecode via `dis`, who compiled this Python, sorting applications / languages / operating systems. Anchored in errors students have already seen (syntax stops everything; run-time stops partway). That evidence-based approach is the right way to teach a dry curriculum item.

It is still a lot of vocabulary for week two or three. The sorting activity and the Make report (`what_runs_this.py`) keep it concrete. Watch exit tickets on "a compiler runs the program"; the Teacher Notes already flag that slip.

### Lesson 8 — Inside the Computer: RAM and CPU

C1.1 and C1.4 with a physical tour, a journey diagram, line labelling, `sys.getsizeof()`, and upgrade scenarios. The curriculum example ("assignment stores a value in RAM, arithmetic happens in the CPU") is the Make task. Excellent alignment.

`id()` and two names pointing at one object is a preview of later object identity. It is easy to over-teach. The plan says "avoid going further"; keep the slides equally restrained. Byte-count differences between the browser (32-bit) and the classroom computer (64-bit) are a callback to Lesson 1 and worth keeping.

### Lesson 9 — Talking Back, and a First Look Ahead

`input()` as string, 88 GB again, then *reading* `if`/`elif`/`else` and a `for` over a list. This is the spiral working: students write input, and only read selection and repetition. The exit ticket traces an `if`; it does not ask them to write one. Make (`welcome.py`) has an optional `if` extension, clearly marked.

The spiral table lists Input in Module 1 as **M**. Students write `input()` and `int()` in Make and in the assignment. That is **W**.

### Lesson 10 — Error Clinic

The three kinds of error side by side, traceback from the bottom up, a library traceback that leaves the student's file, five patients, a bug swap, and an `error_guide.txt` for the toolkit. A4.1 finally gets its own lesson after A4.3 has been practised since Lesson 2. The six-step routine is something students can reuse all year.

Patient 4 (logic error, 512 GB → 0.512 MB) only works if predicting first is already a habit. That is the point of the course. If it is not a habit yet, this patient is the diagnostic.

### Lesson 11 — Review and Assignment Work Period

Predict-off (six programs + lightning), a self-rating table against the test outline, 40 minutes of conferencing, a hand-in checklist that includes the toolkit copy. No exit ticket; a "what I'll review" sentence instead. This is a model work-period lesson for Modules 2–6.

---

## Practice, Quick Builds, assignment, and test

### Practice

One page, ten sections, each opening with Read / Trace / Spot the mistake before Modify and Make. That matches the teaching approach. Files sit at the end of each section.

It is now long. A student opening "practice" after Lesson 8 scrolls past seven earlier sections. Hash links from the home page and the slides land on the right heading; a sticky navbar can still hide it for a moment (noted in earlier audits). Splitting into one page per lesson, already on `tasks.md`, would help more now than it would have at Lesson 2.

The practice page's expectation list is A1.1, A2.1, A2.2, A3.1, A4.3, A4.4, C1.1. Lessons 6–10 practice C2.1, C3.x, C1.4, A4.1, and more A2.2. Tag the page to match, or tag each section when it splits.

### Quick Builds

System Banner (Lesson 3) and Parts Receipt (Lesson 5) are real student pages with a job, a must-list, a plan-it-first step, a checklist, and a four-level rubric. They are the Make product of those lessons, so they cost no extra period. Marking notes exist off-site.

Both require exact layout. That is fair, and it is also where most of the marking time will go. The Banner page honestly explains why facts sit under the box until Lesson 4.

### Assignment: Computer Report Card

Reading first (A1 trace table, A2 `input()` and padding), then write, then run in two places, then explain drive / RAM / CPU / interpreter. One file, one name, copy to `toolkit/` when it works. Rubric uses Knowledge / Application / Thinking / Communication.

This is a full-module assignment. It cannot be finished after Lesson 2, and the "when to do each part" tip is now explicit. The risk is process, not design: nine weeks of a live starter file in `assignment/` while lessons keep adding requirements.

### Test

60 marks, 75 minutes, three parts: 30 reading/tracing, 16 inside the computer, 14 basics (write a short program; find and fix errors). Every code-reading item is the kind of thing the lessons practised. Answers live in `module-01-test-answers.md`. Listed on the overview with no site link.

This meets the course rule that every test includes a code-reading section. It also includes a short write, so the 75:25 reading-to-writing claim for Module 1 is about class time, not about the test.

No lesson quizzes exist. The Scope and Sequence still lists them as part of within-module evaluation. For Growing Success, two Quick Builds + one assignment + one test may be enough evidence; "short quizzes" should either appear in `answer-keys/` or come off the public assessment overview.

---

## Alignment with the course's own rules

| Rule | Module 1 status |
|---|---|
| Read before write | Held in every lesson, practice section, assignment Part A, and test Part 1. |
| Start deep | Held. First program is a real hardware query. |
| One new idea at a time | Held inside each lesson. The *module* adds libraries after Lesson 4; say so on About. |
| Spiral, not silos | Held. `if` and `for` are read in Lesson 9; written later. |
| Practical first | Held. Banner, receipt, folder check, report card. |
| Teacher prompts at first use | Held on plans; speaker notes carry them on slides. |
| PRIMM + Review + Check | Held; timings add to 75. |
| Skill Builder per module | **Not built.** Overview tells teachers to use Practice and exit tickets until it exists. Scope and Sequence still talks as if it exists. |
| Two Quick Builds | Built. |
| Work period before the test | Built (Lesson 11). |
| Spaced review from two or more lessons back | Held in Review stages (spot-checked Lessons 3–10). |
| Toolkit thread | Starts in Lesson 6/11 with `report_card.py`. Field guide and `folder_check.py` also land in `toolkit/`. |
| Expectation tags on lessons | Present. A few are generous (A2.2 on L1, A2.1 on L3–L4). |
| Expectation tags on practice, QBs, assignment, test | Partial. Assignment and QBs are tagged; the test file has codes in its header; the coverage chart does not yet show "assessed in." |
| Canadian spelling | Held in the pages reviewed (`labelled`, `behaviour` not required here, HST, Computers for Schools). |
| No answer keys on the site | Held. |

**Spiral table versus what students actually write in Module 1**

| Idea | Table says (M1) | What happens |
|---|---|---|
| Input and type conversion | M | Students *write* `input()` and `int()` in Lesson 9 Make and assignment Part B. |
| Arithmetic expressions | M | Students *write* a full receipt in Lesson 5. |
| Decisions / loops | R | Accurate: read in Lesson 9, traced on the test, not required in Make. |
| Errors | R | Lesson 10 is diagnose-and-fix, which is more than read. A4.1 is "identify and correct." **W** or a note would be fairer. |

---

## Later modules (plan only)

Modules 3–7 and Computer Science in the World have overview pages that a department head can use. Each has a big idea, a why-students-care, tagged expectations, planned lessons, Quick Builds, an assignment that adds to the toolkit, and a **Then** link to the matching World lesson. That last point was a hole in the November audits; it is closed on the planned overviews.

**What the plan is good at**

- The computer-in-front-of-you theme holds for the whole 110 hours. Specs, speed, passwords, the network, the disk, then a tool for a real person.
- Writing load ramps: 75:25 in Module 1 to 20:80 in Module 7.
- Functions are written in Module 4, lists in Module 5, list algorithms in Module 6. That matches the spiral table.
- Module 7 starts with a teacher-led class project before the independent one. That respects "not project-based from day one."
- World is five hour-long lessons plus a staged research report, not a dumped D-strand unit.
- Teacher notes already flag the hard operational constraints: network blocks (M5), files that persist (M6), never collect real passwords (M4), sample folder not personal files (M6).

**What to watch while writing them**

- **Skill Builders.** If they stay vapour through Module 3, the spiral's "deliberate practice" claim will not be true. Either build Module 1's Skill Builder before Module 3 ships, or stop promising a page that does not exist.
- **Quizzes.** Same.
- **Module 4 ethics.** The overview is already careful. Keep cracking on student-made passwords and class Caesar messages only.
- **Module 5 Lesson 8 (be the server)** and **netsim** will fail in many schools. The overview already has a localhost fallback. Put that on the lesson plan's At a Glance, not only in Notes.
- **Module 6 electricity rates** and Computers for Schools are Ontario-specific; the parked naming discussion in `tasks.md` still applies if the site is offered outside Ontario.
- **Hours.** 15 + 15 + 14 + 15 + 14 + 15 + 16 + 6 = 110. There is no spare week. World lessons sit *between* modules; a teacher who skips them to "catch up" drops D2/D3.
- **Home page planned panels** still hide the lesson list. When a module is Ready, its lessons should move into the panel the way Module 1's did (`tasks.md` already says this).

Module 2 is in progress and was not opened. From the Scope and Sequence only: Spec Checker, 15 hours, `os` / `shutil`, decisions written, two Quick Builds (Storage Unit Converter, Battery Life Estimator), assignment Will It Run?, toolkit file `drive_check.py`. That is the right next theme after Module 1.

---

## First-time teacher risks (priority order)

1. **Start Lesson 1 on the home page opens the plan.** Add a second button, or send Card 3 to the slides with a "read the plan first" line for Sunday-night prep.
2. **Lesson 6 will run long.** First terminal + sample folder + toolkit in 20+10 minutes. Pre-download the tool, or split the Make.
3. **Assignment opened after Lesson 2, finished in Lesson 11.** Make the staged due dates visible on the Module 1 overview, not only on the assignment page.
4. **Skill Builders and quizzes are in the public year plan and not in the repo.** Teachers will look for them. Keep the "until then, use Practice" sentence, and change the Scope and Sequence from "each module has" to "each module will have" until the first one ships.
5. **One practice page for ten lessons.** Fine for the author; clumsy for students and for LMS links. Split when time allows.
6. **About page "one library" claim.** Easy fix; it undercuts trust because Lesson 6 is visibly about `os`.
7. **Expectation tags that overclaim A2.1 and A2.2.** The coverage chart is only as trustworthy as the tags. Lesson 9 is the A2.1/A2.2 lesson; Lesson 1 is sequence only.
8. **No skip link; wide tables on phones** (assignment rubric, Scope and Sequence, some lesson tables). Known from earlier audits; still true in source. Teachers will project desktop; students on phones will still hit practice and the assignment.
9. **Refurbished-computer ideal versus Module 1 reality.** Module 1 itself runs on a normal Python install. The red box is about the *course*. A teacher who can only do Module 1 this semester should be told that clearly on the Module 1 overview (a short "you can teach this module on a managed lab if Python and saved files work" would do).
10. **Author review.** `tasks.md` still marks Lessons 3–11, the assignment, and the test as awaiting author review. This audit is not a substitute for that pass.

---

## What is already excellent (do not dilute)

- Reading before writing is not a slogan. It is the first student action in every lesson, every practice section, the assignment, and the test.
- The step-through box with lock / line-by-line compare / copy is the best implementation of Predict-then-Run in a high-school materials set I have seen described.
- Teacher prompts in the teacher's voice, on the plan and in speaker notes, at first uses.
- Authentic output that depends on where the code runs, used as the concept, not as a caveat.
- OS tabs that remember the reader's choice.
- A public, MIT-licensed course that keeps keys off the website and still tells teachers where they are.
- Feedback on every page, with a no-account path.
- Module overviews that already point at the World lesson after each of Modules 2–6.

---

## Suggested next writes (after Module 2)

These are course-quality items, not Module 2 blockers:

1. Module 1 Skill Builder (short drills: `print`/`sep`/`end`, f-strings, types, traceback). Unlocks the spiral's practice claim.
2. Two short quizzes (Lessons 1–2 were already on the task list; a mid-module quiz after Lesson 5 would also serve Growing Success).
3. Fix the About "one library" sentence; retag A2.1/A2.2; bump Input/Arithmetic in the spiral table to **W** for Module 1.
4. Staged assignment dates on the Module 1 overview.
5. Split the Practice page, or add a sticky mini-nav of lesson anchors.
6. One Skill Builder built in Module 1 is a better template for Modules 3–7 than seven planned bullets.

---

## Method notes

Reviewed in source: Home, About, Before You Begin, How a Lesson Works, Set Up Your Course Folder, Scope and Sequence, Expectation Coverage, Module 1 overview, Lessons 1–11 plans, all 11 slide decks' structure and Lesson 1–2 notes, Practice, both Quick Builds, Assignment and starter file, Module 1 test and the presence of matching answer keys, teaching approach, and overviews for Modules 3–7 and Computer Science in the World.

Not reviewed: Module 2 lesson files and examples; live rendering, steppers in Chromium, or dark-mode behaviour (those were checked in earlier site audits and in `tasks.md` for the recent visual pass).
)
