# ICS3U course audit

**Date:** 10 December 2026  
**Auditor:** Grok, as a pedagogical expert and as a teacher opening the site for the first time  
**Scope:** All introductory pages, every Module 1 lesson (plans, slides, practice, Quick Builds, assignment, test and answer keys), and the *plan* for Modules 3–7 plus Computer Science in the World.  
**Out of scope:** Module 2 lesson details. That module is being written now. Its purpose, hours, and place in the spiral are taken only from the Scope and Sequence and from later modules pointing back to it.

**Sources:** Quarto source under `site/` and teacher-only files under `answer-keys/module-01-about-this-computer/`. This is a materials review, not a live-site crawl.

**Later additions:** Modules 2–5 (10 December 2026) and the Module 6 Lesson 1 experiment (11 December 2026). Their source reviews are in [Module 2](#module-2), [Module 3](#module-3), [Module 4](#module-4), [Module 5](#module-5), and [Module 6](#module-6). The original verdict and Module 1 sections below are unchanged.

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

---

# Module 2

**Date:** 10 December 2026 (same day as the original audit; Module 2 had shipped by this pass)  
**Auditor:** Grok, same dual lens (pedagogy + first-time teacher)  
**Scope:** Module 2 lesson plans 1–11, slide-deck structure, Practice (Lessons 1–10 sections), both Quick Builds, assignment and starter file, Module 2 test and the presence of matching answer keys, Module 2 overview, home-page Module 2 panel, Scope and Sequence Module 2 summary, and the Module 2 column of Expectation Coverage.  
**Out of scope for this pass:** live-site crawl of Module 2 (Chromium stepper checks are recorded in `tasks.md`).

This section adds Module 2 to the audit above. It does not revise the original verdict or the Module 1 write-up.

---

## Verdict (Module 2)

Module 2 is a finished, teachable unit at the same standard as Module 1. A first-time teacher can walk into Lesson 1 of Spec Checker with the same 75-minute script, slides, step-through boxes, practice that starts with reading, two graded Quick Builds, a four-part assignment with a starter file, a work period, and a 60-mark test that is half code-reading.

The spiral holds. Students who spent Module 1 *reading* `input()` and `if` now *write* both, plus arithmetic that explains a real drive, a test plan with expected-before-actual, and a program that answers “will this game run on this computer?” The browser-versus-classroom contrast from Module 1 is reused on purpose: Pyodide reports 1 core and a pretend 4.096 GB drive, half full.

The year around it is still a plan. Skill Builders, quizzes, and the World lesson *Who Builds Computers?* remain promised. A Sunday-night teacher can now teach Modules 1 and 2 in sequence. They still cannot see the rest of the semester as a stack of ready periods.

---

## What a first-time teacher actually does

### Home and overview

The home page Module 2 panel is **Ready**, with 11 lesson rows, Quick Build buttons on Lessons 2 and 5, and an assignment row. It starts **closed** (Module 1 stays open). A visitor who only scans the open panel still sees one finished module. Opening Module 2 shows the same lesson-row pattern as Module 1, including a test row that names the `answer-keys` folder in plain text.

The Module 2 overview matches Module 1’s architecture: big idea, why students care, 17 tagged expectations, lesson rows, anchor programs, assignment, practising, teacher notes, Before / Next / Then. Two notes a first-timer needs are already on the page: the browser is a different computer, and loops in Lesson 9 are a preview. The Skill Builder is still labelled **planned**, with the same “use Practice and exit tickets until then” sentence as Module 1.

Navbar label “2. Spec Checker” no longer says planned. The sidebar copies Module 1’s For teachers / For the class / For students split.

### Lesson 1 — How Many Cores?

Same PRIMM skeleton as Module 1. Students meet `os.cpu_count()`, treat the result as an `int` they can calculate with, and add cores to last module’s report card.

**Pedagogy:** the 1-core browser answer is the teaching point, not a bug. Task Manager / Activity Monitor is ready in Prepare. Who-needs-how-many-cores keeps C1.1 in the room.

**First-timer snag:** Make assumes `report_card.py` is already in `toolkit/` from the Module 1 assignment. Absentees and students who never copied it need a fallback file. At a Glance says “Module 1 used only `platform`.” Module 1 later used `sys`, `os`, and `dis`; the sentence is a teaching simplification.

Clock: Review 5 + Teach 15 + Predict 10 + Investigate 20 + Modify 10 + Make 10 + Check 5 = 75.

### Lesson 2 — Bytes to Gigabytes

The 1 TB box versus 931 GB on the computer is the right deep start for arithmetic. `//`, `%`, and `**` land here because Lesson 3 needs them. The `^` logic-error example is the kind of mistake students will actually make.

**First-timer snag:** the Storage Unit Converter Quick Build is a heavy homework after one lesson. Level 3 requires constants for 1000 and 1024 units, both directions, labelled output, and `//` and `%` at least once, with variables only (`input()` is optional). Ten minutes of class Make, then finish at home. Bring a drive box and a screenshot, as Prepare says.

### Lesson 3 — How Full Is My Drive?

`shutil.disk_usage()` one lesson after `os`, matching the overview’s pacing note. Students start `drive_check.py`, the toolkit file later modules reuse. OS tabs give USB paths. Browser pretend-drive numbers stay the contrast.

**First-timer snag:** Make needs a USB key and a working path. Have a shared key, and a fallback of checking `/` only if keys are scarce. `FileNotFoundError` is in the lesson for a reason.

### Lesson 4 — Asking the User

IPO is named and drawn. `input()` plus `int()`/`float()` is now written, after Module 1’s read. TypeError versus ValueError is taught from the last line of the traceback. The last five minutes of Investigate are an IPO chart for the battery estimator students will write tomorrow. That hand-off is excellent sequencing.

Clock adds to 75.

### Lesson 5 — Making Decisions

Students write `if`/`else` after reading it in Module 1 Lesson 9. Two step-throughs of the same room program (50 free and 120 free) make both branches visible. Make is the Battery Life Estimator Quick Build: capacity and draw in, hours and minutes out, friendly message for a draw of 0 or less, school-day suggestion.

**Pedagogy:** Level 3 stays inside `if`/`else` (two separate decisions). Level 4 “also checks the battery capacity” is reachable with another `if`/`else`; it does not require `elif`, which arrives in Lesson 6. The original plan-watch about `elif` in this Quick Build is milder in the shipped pages than it looked from the overview sentence.

### Lesson 6 — More Than Two Choices

`elif` plus `and`/`or`/`not`, with the `or "yes"` bug and wrong-order `elif` as Investigate/Teach material. Make is `drive_check.py` version 2: three warning levels. Boundaries 75 and 90 are in Prepare.

### Lesson 7 — When Users Type Nonsense

`try`/`except` for `ValueError` and `ZeroDivisionError`; `if` for values that convert but make no sense. Friendly-messages table (what went wrong, what to type instead). Make: unbreakable movie counter. Asking again waits until Module 3; the plan says so.

### Lesson 8 — Testing with a Test Plan

This is the module’s B4.4 / A4.5 lesson, and it is the best new pedagogical piece in Module 2. Students meet a drive rater that “works” on 95 and 50 and fails at 90 (`>` instead of `>=`). Expected is written before Actual. Tests 5 and 8 fail on purpose. Regression testing is named after the fix. Investigate repeats the idea on a battery program whose comment says “0 or less” while the code checks `< 0`.

Make: at least eight rows on the student’s own `drive_check.py`, after changing it to accept typed percents so every boundary can be hit.

**First-timer snag:** the labelled stages add to **70 minutes** (Review 5, Teach 15, Predict 10, Investigate 15, Modify 10, Make 10, Check 5). Steal five from Investigate or fold Check into Make. The assignment later asks for **at least ten** tests; eight here is the rehearsal, ten is the graded bar.

### Lesson 9 — Will This Game Run?

The assignment rehearsed. Constants for requirements, Python can find cores and free space, the user supplies RAM and graphics, `.strip().lower()` for yes/no. First `for` loop over a list: read and modify only; Make allows separate `if`s. OS tabs for finding RAM and the graphics card. Assignment introduced in the last five minutes of Make.

Clock: Review 5 + Teach 15 + Predict 10 + Investigate 15 + Modify 10 + Make 15 + Check 5 = 75. Investigate is short for a first loop; Make is long because it is the assignment draft. That split is honest.

### Lesson 10 — Peripherals and People

C1.3 at last, with ppi from the Pythagorean theorem (B3.2) and a 3-4-5 check of the formula before students trust it. Order of operations from Lesson 2 comes back inside a real formula. Make: two real monitors, recommendations for a gamer, a coder, and a grandparent. Assignment Part D uses today’s vocabulary.

Clock: Review 5 + Teach 15 + Predict 15 + Investigate 15 + Modify 10 + Make 10 + Check 5 = 75.

### Lesson 11 — Review and work period

Predict-Off: six steppers plus a spoken lightning round, then a test check-in table, then 40 minutes of conferencing on Will It Run?. Same pattern as Module 1 Lesson 11.

Hand-in checklist asks for `will_it_run.py` in the assignment folder **and** a copy of `drive_check.py` in `toolkit/`. Those are two products. Scope and Sequence’s toolkit thread is `drive_check.py`; the graded assignment file is `will_it_run.py`. Say both names aloud when you set the due date. Module 3 reuses the toolkit copy.

### Practice, Quick Builds, assignment, test

**Practice** is one long page with After Lesson 1–10 sections. Each section opens with Read and predict, then Spot the mistake. The student banner repeats the 1-core / 4 GB pretend-drive contrast. Same LMS-link clumsiness as Module 1’s single practice page.

**Storage Unit Converter** and **Battery Life Estimator** use Growing Success application / thinking / communication rows. Both start in a 10-minute Make and finish for next class.

**Will It Run?** is four parts, like Module 1: read a short checker, write against a real store page, test plan, recommendation paragraph. Staged dates: Part A after Lesson 7, Part B after Lesson 9, Part C after Lesson 8 once Part B runs, Part D after Lesson 10, finish in Lesson 11. Those dates live on the assignment page. Put them on the Module 2 overview as well (the Module 1 audit asked for the same).

Part C’s ten tests (three normal, three boundary, three invalid, plus extras) is a jump from Lesson 8’s eight. The format is identical, so the jump is quantity, not genre. Tip on the page: change the constant to test cores and free space, because Python cannot fake the hardware.

**Test:** 75 minutes, 60 marks, teacher-only in `answer-keys/module-02-spec-checker/`. Part 1 tracing 30, Part 2 specs/peripherals/testing 16, Part 3 write 14. Half the marks are reading. No lesson quizzes exist; same Scope and Sequence overclaim as Module 1.

Answer keys are complete: Lessons 1–11, practice, both Quick Build marking notes, assignment marking notes, test and answers. Off the site.

---

## Alignment with the course’s own rules

| Rule | Module 2 status |
|---|---|
| Read before write | Held in every lesson, practice section, assignment Part A, and test Part 1. |
| Start deep | Held. First program counts this computer’s cores; first arithmetic explains a 1 TB box. |
| One new idea at a time | Held inside each lesson. `os` then `shutil`; `if`/`else` then `elif`; `try`/`except` then test plans. |
| Spiral, not silos | Held. Loop is read/modify in Lesson 9; writing loops is Module 3. `input()` and `if` move from M (Module 1) to W. |
| Practical first | Held. Drive gauge, movie counter, will-this-game-run, monitor for a grandparent. |
| Teacher prompts at first use | Held: `os.cpu_count()`, `shutil.disk_usage()`, `//` `%` `**`, IPO charts, `if`/`else`, `elif`, `and`/`or`/`not`, `try`/`except`, test cases, constants, `.strip()`/`.lower()`, first loop, peripherals, checking a formula. |
| PRIMM + Review + Check | Held. Lesson 8’s labelled stages add to 70; every other lesson checked adds to 75. |
| Skill Builder per module | **Not built.** Overview tells teachers to use Practice and exit tickets. Same gap as Module 1, now through two modules. |
| Two Quick Builds | Built. |
| Work period before the test | Built (Lesson 11). |
| Spaced review from two or more lessons back | Held (spot-checked Reviews in Lessons 4, 7, 10; Lesson 11 rounds mix the module). |
| Toolkit thread | `drive_check.py` built in Lessons 3, 6, and 8; copied in Lesson 11. Assignment product is a second file, `will_it_run.py`. |
| Expectation tags on lessons | Present on every lesson. Overview’s 17 codes match lesson tags (`tasks.md`: coverage script reports no mismatches; 26 of 57 taught). |
| Canadian spelling | Held. |
| No answer keys on the site | Held. |

**Spiral table versus what students actually write in Module 2**

| Idea | Table says (M2) | What happens |
|---|---|---|
| Input and type conversion | W | Accurate: written from Lesson 4, required in both Quick Builds and the assignment. |
| Arithmetic expressions | W | Accurate: `//` `%` `**` written in Lesson 2 and the Storage Unit Converter. |
| Decisions | W | Accurate: `if`/`else` written in Lesson 5, `elif` in Lesson 6. |
| Loops | M | Accurate: read and modify in Lesson 9; Make allows separate `if`s. |
| Test plans | W | Accurate: first full B4.4 in Lesson 8; assignment Part C. |
| Errors | W | Accurate: `try`/`except` written in Lesson 7; logic errors taught at boundaries in Lessons 5–8. |

---

## Expectation tagging (Module 2)

The overview lists A1.1, A1.3, A1.4, A2.1, A2.2, A4.1, A4.3, A4.5, B1.1, B1.3, B2.5, B3.2, B3.3, B4.4, C1.1, C1.2, C1.3. Coverage confirms those land on lessons. Three codes the work actually does are missing from the Module 2 column:

- **A3.1** (use existing library functions). Students call `os.cpu_count()`, `shutil.disk_usage()`, and (in Lesson 10) `math.sqrt`. Coverage still shows A3.1 as Module 1 only, with Module 3 planned. The work is here.
- **A4.2** (professional conventions). Constants, comments, IPO charts in comments, and lined-up output are required in both Quick Builds and the assignment. Coverage leaves A4.2 on Module 1 (and Module 7 planned).
- **A4.4** (trace programs). Every Predict stage, the practice page, assignment Part A, and test Part 1 are tracing. Coverage leaves A4.4 on Module 1 (and later modules planned).

The coverage chart is only as trustworthy as the tags. Module 1’s audit said the same about A2.1/A2.2. Here the under-tagging is the reverse problem: the lessons do the work, the chart is silent.

---

## Pedagogy (what to keep)

The computer-in-front-of-you theme survives the jump from “what is this machine?” to “does it meet a need?” Cores, drive fullness, and a real game’s minimums are authentic problems. Spec sheets in the room are in the teacher notes for a reason.

Logic errors are taught as *the program ran and lied*: `^` versus `**`, `or "yes"`, `>` versus `>=` at 90, a comment that says “0 or less” while the code checks `< 0`. That is how A4.1 becomes more than syntax.

IPO charts before code, and expected results before runs, make B1.3 and B4.4 visible thinking rather than a worksheet afterthought.

The Lesson 9 loop preview is disciplined. Students see why a list of checks is shorter than six more `if`s; they are allowed to write separate `if`s in Make. Module 3 inherits a reason to care about loops.

Lesson 10’s 3-4-5 check of the hypotenuse formula is the right way to introduce B3.2: trust the formula only after a triangle you can count on your fingers.

---

## First-time teacher risks (Module 2, priority order)

1. **Lesson 1 Make depends on the Module 1 toolkit file.** Have a spare `report_card.py` for anyone who missed the copy.
2. **Lesson 3 USB paths.** One shared key and the OS tabs; `/` is the fallback.
3. **Lesson 2 Quick Build load.** Variables-only converter in both unit systems, both directions, with `//` and `%`, after one arithmetic lesson. Budget the homework conversation.
4. **Lesson 8 is five minutes short** on the labelled clock. Ten tests on the assignment versus eight in Make: say the extra two are the “plus extras” once Part B exists.
5. **Two files at hand-in.** `will_it_run.py` is the assignment; `drive_check.py` is the toolkit copy Module 3 will open. Put both on the overview’s assignment blurb.
6. **Home panel starts closed.** Fine if you want Module 1 as the front door; open Module 2 too if you are mid-course.
7. **Skill Builder and quizzes still vapour**, now through two Ready modules. Scope and Sequence still talks as if each module has them.
8. **World *Who Builds Computers?*** is still a planned row. A teacher who finishes Lesson 11 on Friday has nowhere to go on Monday for D3.1/D3.5 except the overview table.
9. **L1 “only `platform`” line** and the missing A3.1/A4.2/A4.4 tags are trust nits, same family as Module 1’s About “one library” sentence.
10. **Author review.** `tasks.md` still marks the whole of Module 2 as awaiting author review. This write-up is not a substitute for that pass.

---

## What is already excellent in Module 2 (do not dilute)

- The 1 TB / 931 GB story as the reason to learn `//`, `%`, and `**`.
- Test plans that fail on purpose at the boundary the teacher “tried” and missed.
- IPO named, drawn, then used as the plan for the next day’s Quick Build.
- Browser 1-core / half-full pretend drive treated as data, the same way Module 1 treated `platform`.
- Assignment that checks a real publisher’s requirements against *this* computer, with a recommendation to a person.
- Loop preview that stays a preview.
- Complete teacher-only keys for every lesson, practice, both Quick Builds, the assignment, and the test.

---

## How this updates the original later-module remarks

The original audit’s Module 2 paragraph (plan only) named the right theme, hours, libraries, Quick Builds, assignment, and toolkit file. Those all shipped.

Confirmed from source, and left as notes rather than rewritten above:

- Skill Builder still planned (the original “watch” still applies, now through two modules).
- Lesson 9 loop is modify-only; Make may use separate `if`s.
- Assignment Part C really does ask for at least ten tests.
- Battery Life Estimator Level 3 stays in `if`/`else`; Level 4’s extra capacity check does not require `elif`.
- When Module 2 became Ready, its lessons moved into the home panel, as `tasks.md` said they should. The panel starts closed.

Suggested next writes in the original audit (Skill Builder, quizzes, About “one library”, staged assignment dates on the overview, split Practice) remain the right course-quality list. Add: retag A3.1, A4.2, and A4.4 onto the Module 2 lessons that already do that work; put both hand-in filenames on the Module 2 overview; fix Lesson 8’s five-minute gap.

---

## Method notes (Module 2)

Reviewed in source: Module 2 overview; Lessons 1–11 plans (At a Glance through After / Teacher Notes); slide-deck headings for the same lessons; Practice headings and Lesson 1 section; both Quick Builds; assignment and `examples/m02_will_it_run_starter.py`; Module 2 test (all three parts) and the file list under `answer-keys/module-02-spec-checker/`; home-page Module 2 panel; Scope and Sequence Module 2 block; Expectation Coverage rows for A1–A4, B1–B4, and C1.

Not reviewed in this pass: live rendering of Module 2 steppers (see `tasks.md`: 106 steppers run in Chromium); World lesson pages beyond the planned table.

---

# Module 3

**Date:** 10 December 2026  
**Auditor:** Grok, same dual lens (pedagogy + first-time teacher)  
**Scope:** Module 3 lesson plans 1–10, slide-deck structure, Practice (Lessons 1–9 sections), both Quick Builds, assignment and skeleton file, Module 3 test and the presence of matching answer keys, Module 3 overview, home-page Module 3 panel, Scope and Sequence Module 3 summary, and the Module 3 column of Expectation Coverage.  
**Out of scope:** Module 4 lesson details; a live-site crawl of Module 3 (66 steppers in Chromium are recorded in `tasks.md`).

This section adds Module 3 to the audit. It does not revise the original verdict or the Module 1 write-up.

---

## Verdict (Module 3)

Module 3 is a finished, teachable unit at the same standard as Modules 1 and 2, in ten lessons rather than eleven (14 hours on the year plan). A first-time teacher can walk in with the same 75-minute script, slides, practice that starts with reading, two graded Quick Builds, a four-part assignment with a skeleton, a work period, and a 60-mark test that is half code-reading.

This is where the spiral pays its first large dividend. Students who only *read* `for` in Module 1 and *modified* one in Module 2 now *write* `for`, `while`, nested loops, counters, and a short `def`. The computer-in-front-of-you theme becomes a stopwatch: the same loop is slower in the browser than on the classroom computer, a single Python loop uses one core, and a formula beats a loop for 1 + 2 + … + *n*.

The year around it is still a plan. Skill Builders, quizzes, and the World lesson *Faster Than One Computer* remain promised. A Sunday-night teacher can now teach Modules 1–3 in sequence.

---

## What a first-time teacher actually does

### Home and overview

The home page Module 3 panel is **Ready**, with 10 lesson rows, Quick Build buttons on Lessons 3 and 5, an assignment row, and a test row that names `answer-keys`. Like Module 2, it starts **closed**. Navbar “3. Benchmark Lab” no longer says planned.

The overview matches the earlier modules: big idea, why students care, 13 tagged expectations, lesson rows, anchor programs, assignment, practising, teacher notes, Before / Next / Then. Two notes a first-timer needs are already on the page: step-through boxes stop after 2,000 steps (so infinite-loop examples end safely), and functions arrive late and lightly. The Skill Builder is still **planned**.

Reaction timers need a real keyboard, so they run only on the classroom computer. Timing programs use runnable cells; step-through boxes hold short loops you can trace. That split is the right engineering for Pyodide.

### Lesson 1 — How Fast Is This Computer?

A benchmark is named as a loop with a stopwatch around it. Students write `for` / `range()` and `time.perf_counter()`, and start `benchmark.py`. Off-by-one and indentation mistakes appear on day one.

Clock: Review 5 + Teach 15 + Predict 10 + Investigate 20 + Modify 10 + Make 10 + Check 5 = 75.

### Lesson 2 — Counting and Adding

Counters, accumulators, `+=`, and Gauss’s formula versus a loop. The formula often prints `0.000000` in the browser; that is the teaching point (C1.4: the CPU did almost no work). Make is five minutes plus homework: add 1 to *n* both ways for a thousand, a million, and ten million.

Clock: Review 5 + Teach 15 + Predict 5 + Investigate 25 + Modify 10 + Make 5 + Check 5 = **70**. Steal five from Investigate or extend Make.

### Lesson 3 — A Fair Benchmark Suite

Nested loops, prime checking (B3.2), a three-test suite, median of three runs. `break` is first met here. Make is the Download Time Table Quick Build: nested loops, bits versus bytes, aligned columns.

Clock: Review 5 + Teach 15 + Predict 10 + Investigate 25 + Modify 10 + Make 10 + Check 5 = **80**. The suite itself is a long read. Cut five from Investigate, or accept that the Quick Build is almost all homework.

### Lesson 4 — Run It Everywhere

The same code in Thonny, the browser, and Colab. WebAssembly and data-centre prompts; a class table; a paragraph that rehearses the assignment report. A simple Python loop uses one core, so extra cores do not help. Prepare: check that Colab works on school accounts. Teacher notes already say: if Colab is blocked, demo it or use Callysto. `tasks.md` still flags Colab sample values as unconfirmed.

Clock adds to 75. There is no named Predict stage; Teach is 10 minutes and Investigate is 30, which fits a measurement lesson.

### Lesson 5 — Keep Going Until…

`while`, ask-until-valid (the promise from Module 2 Lesson 7), infinite loops that the stepper stops at 2,000 steps, OS-specific stop keys. Make is the Study Timer Quick Build, with `SECONDS_PER_MIN = 0.01` so it can be tested in class.

Clock: Review 5 + Teach 15 + Predict 10 + Investigate 25 + Modify 10 + Make 10 + Check 5 = **80**. Same squeeze as Lesson 3.

### Lesson 6 — Reaction Timer

People as the thing being timed. `random.randint()`, `uniform()`, `choice()`, `seed()`. Best-of-five tracks the lowest time. Seeded examples make the lesson testable. Classroom computer only for the live timer.

Clock adds to 75.

### Lesson 7 — Is Shuffle Really Random?

The music-app complaint, answered by simulation: 20 shuffles look unfair, 1000 even out. First time students *change* items in a list (`counts[i] += 1`). Two-dice chart shows an uneven distribution that is still fair. Make is five minutes plus homework.

Clock adds to 75.

### Lesson 8 — Plan It, Then Wrap It

Flow chart (Mermaid, checked in Chromium), pseudocode, skeleton, `def` / parameters / `return` / local versus global. Students have called functions since Module 1; today they write them. Make: rebuild the Lesson 3 suite as functions and copy `benchmark.py` into the toolkit. Assignment and its flow chart are introduced at the end.

The overview’s “functions arrive late and lightly” is half true. Predict and Investigate are reading. Make asks for three job functions, timing functions, `median_of_three`, and a results table, then homework. The assignment then writes `words_per_minute` and `one_round` from a skeleton. Scope and Sequence is the more accurate sentence: students write short ones with `def`.

Clock: Review 5 + Teach 15 + Predict 15 + Investigate 15 + Make 10 + Check 5 = **65**. There is no Modify stage. Ten minutes of Make for a first `def` plus wrapping a whole suite is the tightest period in the module. Use the optional `l08_reaction_skeleton.py` in class, and treat the suite wrap as homework.

Lesson 8 answer keys note that the string test can run much faster inside a function (a CPython optimization). Students may notice; have a one-line answer ready.

### Lesson 9 — Debugging a Loop

Bugs that give no traceback: trace table, debug print, off-by-one. Three broken benchmarks, each with a different method. This is B4.5 taught as a craft, after Module 1’s Error Clinic taught tracebacks.

Clock: Review 5 + Teach 15 + Predict 10 + Investigate 30 + Modify 5 + Make 5 + Check 5 = 75. Investigate is long on purpose.

### Lesson 10 — Review and work period

Predict-Off, test check-in, 40 minutes of conferencing. Checklist asks for `typing_test.py` **and** toolkit `benchmark.py`. Two products, same pattern as Module 2.

### Practice, Quick Builds, assignment, test

**Practice** is one long page, After Lesson 1–9, each opening with Read and predict then Spot the mistake.

**Download Time Table** (Lesson 3): nested loops, `size * 8 / speed`, `end=""`, four sizes and four speeds. Level 3 is a lot after one nested-loop lesson; the 1000 MB at 100 Mbps = 1.3 minutes check is the right anchor.

**Study Timer** (Lesson 5): two `while` loops, constants, no break after the last session. The test constant is the pedagogical gift: students can finish in a period. Level 4 (longer break every fourth session) stays inside `if`/`while`.

**Typing Speed Test:** four parts. Part A traces `accuracy()` (a missed space wrecks later characters). Part B completes a skeleton: two DONE functions, two TODO functions, a TODO main loop. Part C is a flow chart *before* writing Part B. Part D is a benchmark report on at least two computers (classroom, home, browser, or Colab). Staged dates all cluster after Lesson 8, except Part D which also needs Lesson 4. Put those dates on the overview.

Part D allows the browser as the second computer. That is the same physical machine as the classroom run, which is exactly Lesson 4’s point if the paragraph names WebAssembly. A home computer or a phone is the stronger comparison; say so when you set the task.

**Test:** 75 minutes, 60 marks. Part 1 tracing 30, Part 2 benchmarks/planning/computers 16 (median versus mean, browser slower, extra cores, a flow chart, formula versus loop, `seed` and `shuffle`), Part 3 write 14, including `is_prime(n)` as a function. Half the marks are reading. Question 16 is the first test item that requires writing `def`.

Answer keys are complete, including a sample `benchmark.py` and a sample report. Off the site.

---

## Alignment with the course’s own rules

| Rule | Module 3 status |
|---|---|
| Read before write | Held in every lesson, practice section, assignment Part A, and test Part 1. |
| Start deep | Held. First program times counting to a million on this computer. |
| One new idea at a time | Held inside each lesson. `for` then counters then nested then `while` then `random` then `def`. |
| Spiral, not silos | Held. Loops move from R/M to W. Functions start here and deepen in Module 4. Lists of counts preview Module 6. |
| Practical first | Held. Benchmark suite, study timer, reaction test, shuffle fairness, typing test. |
| Teacher prompts at first use | Held: `for`/`range()`, `perf_counter()`, counters, `+=`, nested loops, `break`, median, WebAssembly, `while`, infinite loops, `random`, `shuffle`, indexes, flow charts, pseudocode, `def`/`return`, locals, debug prints, off-by-one. |
| PRIMM + Review + Check | Held in spirit. Lesson 4 has no named Predict; Lesson 8 has no Modify. Lessons 2, 3, 5, and 8 clocks do not add to 75. |
| Skill Builder per module | **Not built.** Now through three Ready modules. |
| Two Quick Builds | Built. |
| Work period before the test | Built (Lesson 10). |
| Spaced review | Held (Reviews reach back to Module 2; Lesson 10 mixes the module). |
| Toolkit thread | `benchmark.py` built in Lessons 1, 3, and 8; copied in Lesson 10. Assignment product is a second file, `typing_test.py`. Module 4 is written to import the toolkit copy. |
| Expectation tags on lessons | Present. Overview’s 13 codes match lesson tags (`tasks.md`: no mismatches; 31 of 57 taught). |
| Canadian spelling | Held. |
| No answer keys on the site | Held. |

**Spiral table versus what students actually write in Module 3**

| Idea | Table says (M3) | What happens |
|---|---|---|
| Decisions | (already W in M2) | Reused inside loops (primes, best-so-far, ask-until-valid). |
| Loops | W | Accurate: `for` written from Lesson 1, `while` from Lesson 5, nested from Lesson 3. |
| Functions | R/M originally; Scope now says write short `def` | Accurate as revised: read in Predict, write in Lesson 8 Make and assignment Part B. |
| Lists | M | Accurate: a list of counts is updated; creating list algorithms is Module 6. |
| Errors | W | Accurate: infinite loops, off-by-one, `IndexError`, bugs with no traceback. |

---

## Expectation tagging (Module 3)

The overview lists A2.2, A2.3, A3.1, A3.2, A4.1, A4.4, B1.1, B2.1, B2.4, B3.2, B4.5, C1.2, C1.4. Coverage confirms those land on lessons. A3.1 is tagged here (unlike Module 2). A3.2 and B2.1/B2.4 land on Lesson 8, which is the right home.

Codes the work also does, still silent in the Module 3 column:

- **A4.2** (conventions). Constants, comments, and skeletons are required in both Quick Builds and the assignment.
- **A4.5 / B4.4** (test cases / test plans). Lesson 3’s median-of-three and the Study Timer’s 1-session / 3-session checks are testing. The formal test-plan table stays in Module 2; a one-line tag or a “reused from Module 2” note would tell the truth.
- **B3.3** (exceptions). Lesson 5’s ask-until-valid loop finishes Module 2’s job with `while`, not `except`. Fair to leave the code on Module 2 if the overview says the loop is the new piece.

---

## Pedagogy (what to keep)

A benchmark as a loop plus a stopwatch is the right deep start. Fair tests (repeat, take the median, close other programs) make “how fast is this computer?” a science question, not a single `print` of `perf_counter()`.

The three-place run (classroom, browser, Colab) turns Module 1’s platform contrast into a measurement. “More cores ≠ faster for this program” is the honest C1.4 follow-up, and it tees up the World lesson *Faster Than One Computer*.

Ask-until-valid in Lesson 5 keeps a promise from Module 2. The 2,000-step stepper limit is used as a teaching tool for infinite loops, not hidden as a platform quirk.

Shuffle-as-simulation is authentic: students already believe the music app is broken. Twenty trials versus a thousand is a statistics lesson they can see in hash marks.

Functions wrapped around a suite students already own is a better first `def` than a toy `add(a, b)`. The assignment skeleton (DONE versus TODO) is B2.1 done properly.

Lesson 9’s three methods for bugs that do not crash is the missing half of Module 1’s Error Clinic.

---

## First-time teacher risks (Module 3, priority order)

1. **Lesson 8’s labelled clock is 65 minutes, and Make is a whole suite in functions.** Use the reaction skeleton in class. Send the suite wrap home. Introduce the assignment in the last five minutes, as the plan says.
2. **Lessons 3 and 5 add to 80.** Nested loops plus a table Quick Build, and `while` plus a Study Timer, will run long. Protect Modify; let Make start as homework.
3. **Lesson 2 adds to 70, with a five-minute Make.** The loop-versus-formula program is the homework.
4. **Colab may be blocked.** Have the projector demo and the Callysto fallback ready before period 4. Sample Colab numbers in the materials are still unconfirmed.
5. **Reaction timers are classroom-only.** Do not try to run them in the stepper. Students on Chromebooks need a real key press that `input()` can see.
6. **Two files at hand-in.** `typing_test.py` is the assignment; `benchmark.py` is the toolkit copy Module 4 will import.
7. **Part D’s “second computer” can be the browser.** Accept it when the paragraph names WebAssembly; push for a home machine when you can.
8. **Skill Builder and quizzes still vapour**, now through three Ready modules. The original audit said that if they stayed vapour through Module 3, the spiral’s deliberate-practice claim would not be true. That is now the situation. Practice pages and exit tickets are carrying the load.
9. **World *Faster Than One Computer*** is still a planned row. Lesson 4 already teaches “one core”; the World hour is where D2.1 (parallel and distributed) should land.
10. **Author review.** `tasks.md` still marks the whole of Module 3 as awaiting author review.

---

## What is already excellent in Module 3 (do not dilute)

- A million counted with a stopwatch as the first loop students write.
- Median of three as the meaning of a fair test.
- The same program timed in three places, with WebAssembly named.
- Ask-until-valid delivered after Module 2 promised it.
- `SECONDS_PER_MIN = 0.01` so a study timer can be tested.
- Shuffle simulation that lets 20 trials lie and 1000 tell the truth.
- A skeleton with DONE and TODO, and a flow chart required before the write.
- Debug prints and trace tables for loops that do not crash.
- Complete teacher-only keys, including a sample report.

---

## How this updates the original later-module remarks

The original audit’s Module 3 plan named the right theme, hours, Quick Builds, assignment, and toolkit file. Those all shipped. Scope and Sequence was updated so “first functions” includes writing short `def`s, matching Lesson 8 and the assignment.

Confirmed from source:

- Skill Builder still planned (the original watch, now through three Ready modules).
- Functions are written, more than “read and modify,” which is why the Scope sentence changed.
- Home panel is Ready and starts closed, like Module 2.
- The 2,000-step stepper limit and classroom-only reaction timers are documented on the overview.

Suggested next writes from the original list still apply. Add: fix the Lesson 2 / 3 / 5 / 8 clocks; put both hand-in filenames and the assignment’s staged dates on the Module 3 overview; decide in print whether the browser counts as Part D’s second computer; confirm Colab sample times; build one Skill Builder before Module 4 ships.

---

## Method notes (Module 3)

Reviewed in source: Module 3 overview; Lessons 1–10 plans (At a Glance through After / Teacher Notes); slide-deck headings for the same lessons; Practice headings; both Quick Builds; assignment and `examples/m03_typing_test_skeleton.py`; Module 3 test (all three parts) and the file list under `answer-keys/module-03-benchmark-lab/`; home-page Module 3 panel; Scope and Sequence Module 3 block; Expectation Coverage rows that list Module 3 lessons.

Not reviewed in this pass: live rendering of Module 3 steppers (see `tasks.md`: 66 steppers run in Chromium); World lesson pages beyond the planned table.

---

# Module 4

**Date:** 10 December 2026 (after a two-hour wait while the module was finished)  
**Auditor:** Grok, same dual lens (pedagogy + first-time teacher)  
**Scope:** Module 4 lesson plans 1–11, slide-deck structure, Practice (Lessons 1–10), both Quick Builds, assignment and two skeleton files, Module 4 test and the presence of matching answer keys, Module 4 overview, home-page Module 4 panel, Scope and Sequence Module 4 summary, and the Module 4 column of Expectation Coverage.  
**Out of scope:** a live-site crawl (72 new/changed steppers in Chromium are recorded in `tasks.md`).

This section adds Module 4 to the audit. It does not revise the original verdict or the Module 1 write-up.

---

## Verdict (Module 4)

Module 4 is a finished, teachable unit at the same standard as Modules 1–3: 11 lessons, 15 hours, two Quick Builds, a four-part assignment with two skeleton files, a work period, and a 60-mark test that is half code-reading. `tasks.md` reports every labelled clock adds to 75.

The spiral holds. Students who met `def` in Module 3 now write functions that return from a loop, put them in a module they `import`, and prove the module with a test plan. Binary and hex land as the reason colour codes and MAC addresses look the way they do; `ord()` and `chr()` become a Caesar cipher that students then break. Ethics are written into the materials: never a real password, cracking only on made-up strings and class Caesar messages, hashes not encryption, SHA-256 as a demo with bcrypt/Argon2 named.

The year around it is still a plan. Skill Builders, quizzes, and the World lesson *Security as a Career* remain promised. A Sunday-night teacher can now teach Modules 1–4 in sequence. Module 5 is the first unit that will fail on a locked-down lab.

---

## What a first-time teacher actually does

### Home and overview

The home page Module 4 panel is **Ready**, with 11 lesson rows, Quick Build buttons on Lessons 4 and 5, an assignment row, and a test row. Like Modules 2 and 3, it starts **closed**. Navbar “4. Passwords and Secret Messages” no longer says in progress.

The overview matches the earlier modules. Teacher notes a first-timer needs are already there: never ask for real passwords; hashing is one-way; imports need two files side by side on the classroom computer (step-through boxes cannot import student files); cracking stays on made-up passwords and class Caesar messages.

The Skill Builder is still **planned**.

### Lessons 1–2 — Binary, hex, text as numbers

Lesson 1: everything is binary; hex is how people write it; this site’s teal `#0f766e`; `uuid.getnode()` for a MAC address (real on the classroom computer, made-up in the browser). Clock includes a 5-minute Spot the Problem and still adds to 75.

Lesson 2: `ord()`, `chr()`, ASCII, Unicode, why an emoji is four bytes, `"Zebra" < "apple"`, and the “letter after z” bug that Lesson 9’s cipher will fix. SMS hook: 160 characters, or 70 with an emoji.

### Lessons 3–5 — Strings, methods, functions

Lesson 3: indexes and slices; a password shown as stars except the last two; strings are immutable (`TypeError` if you try to change a character). Colour-code split of `0f766e`.

Lesson 4: methods, `in`, `"-5".isdigit()`, the discarded-result bug (no error message). Make is the Username Maker Quick Build: first initial + six cleaned letters of the last name + two-digit year (`alovela29`, `gobrien28`).

Lesson 5: `return` inside a loop, functions calling functions, local versus global (the course avoids the `global` keyword). Make is the File Name Cleaner: `keep_char()` and `clean_name()`, tested on at least five names. This is Module 3 Lesson 8’s `def` grown into decision-making functions.

Typical clock: Review 5 + Teach 15 + Predict 10 + Investigate 25 + Modify 5 + Make 10 + Check 5 = 75.

### Lesson 6 — Password Strength Checker

Small functions become a module. `password_tools.py` imported by `check_password.py`. A test plan in code; at least six written tests. Assignment introduced here. Imports run only on the classroom computer with both files in one folder.

Scoring in this lesson is out of 5. The assignment’s `score()` is out of 6 (it adds a small-letter point). Say that aloud when you introduce Part B, or students will “fix” the assignment to match Lesson 6.

### Lesson 7 — How Long to Crack?

Length beats complexity, counted with `**`. Python times how fast it can guess a PIN; crack time is estimated at 10 billion guesses per second against a stolen hash. Passphrases with `secrets`. Make: a table of crack times for lengths 4–16.

Scope and Sequence still says the crack-time estimator uses “the Module 3 benchmark.” The shipped lesson uses a guess-speed program instead (`tasks.md` notes the change). Align the Scope sentence.

### Lessons 8–10 — Hashes, ciphers, malware

Lesson 8: `hashlib`, salt, login demo with three tries. Have I Been Pwned on the projector with a class address, never a student’s. SHA-256 caveat is in the teacher notes.

Lesson 9: Caesar with `%` wraparound; brute force (26 keys); frequency analysis (al-Kindi); D2.1 research task in practice. Class messages only.

Lesson 10: malware table, double extensions, link-reading, eight-part protection plan (C2.2). Screenshots only; no real malware or live phishing sites. OS tabs for showing file extensions. Make starts assignment Part D.

### Lesson 11 — Review and work period

Predict-Off, test check-in, 40 minutes of conferencing. Hand-in: `password_tools.py` and `password_app.py` in the assignment folder, plus toolkit copy of `password_tools.py`.

### Practice, Quick Builds, assignment, test

**Practice** is one long page, After Lesson 1–10. Lesson 9 includes a short cryptography research task. Lesson 8’s spot-the-mistake error object is `'_sha2.SHA256Type'` in the browser and `'_hashlib.HASH'` in Thonny; the answer key says so.

**Username Maker** and **File Name Cleaner** are Growing Success Quick Builds, started in a 10-minute Make.

**Password Toolkit:** Part A traces `describe_password()` (including a weak 3-of-3 and a strong 1-of-3). Part B completes two skeletons: a module (`score`, `character_pool`, `crack_seconds`, `make_passphrase` with `secrets`) and a menu app that imports it. Part C: at least ten tests, expected first. Part D: home system protection plan, eight specific steps. Never type a real password. Staged dates live on the assignment page.

**Test:** 75 minutes, 60 marks (tracing 30, concepts 16, write 14). Keys complete, including run samples in `answer-keys/.../solutions/`. Off the site.

---

## Alignment with the course’s own rules

| Rule | Module 4 status |
|---|---|
| Read before write | Held. |
| Start deep | Held. Binary via this site’s colour and a MAC address; passwords via made-up examples students actually use. |
| One new idea at a time | Held. Binary then text codes then indexes then methods then `return` in a loop then a module. |
| Spiral, not silos | Held. Functions deepen from Module 3; test plans return from Module 2; `%` wraparound reuses Lesson 2’s “next letter” bug. |
| Practical first | Held. Username maker, file-name cleaner, crack table, login demo, protection plan. |
| Teacher prompts at first use | Held (indexes, slices, immutable strings, methods, `in`, `return` in a loop, modules, `secrets`, hashing, salt, `%`, malware, `endswith`). |
| PRIMM + Review + Check | Held; clocks add to 75. |
| Skill Builder per module | **Not built.** Now through four Ready modules. |
| Two Quick Builds | Built. |
| Work period before the test | Built (Lesson 11). |
| Toolkit thread | `password_tools.py` is the student’s first reusable module. Later toolkit files are written to import from each other the same way. |
| Never real passwords | Held on overview, assignment warning, Lesson 8, and practice banner. |
| Canadian spelling | Held. |
| No answer keys on the site | Held. |

---

## Expectation tagging (Module 4)

Overview and coverage list A1.2, A3.1, A3.2, A4.1, A4.4, B1.1, B2.3, B4.4, C2.2, D2.1. A4.1 and A4.4 are tagged here (the Module 2 under-tag of A4.4 is partly repaired). B2.3 lands on Lesson 6, which is the right home. A4.2 (conventions) is still silent despite docstrings, module layout, and two named files. Coverage: 35 of 57 taught after this module.

---

## Pedagogy (what to keep)

Length-beats-complexity with a table of years is the right way to change what students believe about passwords.

A module they wrote, imported, and tested is B2.3 as a craft, not a vocabulary word.

Hash versus encryption is kept simple and then used: Lesson 8 stores fingerprints; Lesson 9 sends a secret you can get back.

The Caesar they write is the Caesar they break. Twenty-six keys after millions in Lesson 7 makes brute force *feel* different.

The protection plan is C2.2 with eight named habits, not a poster of “be careful.”

---

## First-time teacher risks (Module 4, priority order)

1. **Imports fail in the browser.** Lesson 6 and the assignment need both files in one folder on the classroom computer. Download them in Prepare, as the plan says.
2. **Score out of 5 in Lesson 6, out of 6 on the assignment.** Tell students the extra point is the small-letter check.
3. **Never a real password**, including in test plans and screenshots. Repeat it the day you introduce the assignment.
4. **Have I Been Pwned** is a projector demo with a class address.
5. **Scope still names the Module 3 benchmark** for crack time; the lesson uses a guess-speed program.
6. **Two assignment files** plus a toolkit copy of one of them. Put the names on the overview.
7. **Skill Builder and quizzes still vapour**, now through four Ready modules.
8. **World *Security as a Career*** is still a planned row.
9. **Author review** is still open in `tasks.md`.

---

## What is already excellent in Module 4 (do not dilute)

- This site’s own colour as the first hex to decode.
- `"Zebra" < "apple"` and the letter after `z` as bugs that later lessons pay off.
- A test plan that catches a case-sensitivity bug in the student’s own scorer.
- `secrets` for passphrases, not `random`.
- Salt shown as two identical passwords hashing differently.
- Malware and phishing as screenshots and string methods, not live samples.
- Complete teacher-only keys, including sample solutions.

---

## How this updates the original later-module remarks

The original audit asked Module 4 to keep cracking on student-made passwords and class Caesar messages only. The shipped notes, assignment warning, and Lesson 9 practice do that.

The original “build one Skill Builder before Module 4 ships” did not happen. Practice and exit tickets are still carrying retrieval.

`tasks.md` records that Module 3’s Lesson 2 / 3 / 5 / 8 clocks, flagged in the Module 3 write-up, were later made to add to 75.

---

## Method notes (Module 4)

Reviewed in source: Module 4 overview; Lessons 1–11 plans (At a Glance through clocks and teacher notes); both Quick Builds; assignment and both skeletons; Module 4 test header and Part 1 start; answer-key file list including `solutions/`; home-page Module 4 panel; Scope and Sequence Module 4 block; Expectation Coverage rows that list Module 4 lessons.

Not reviewed in this pass: live rendering of Module 4 steppers (see `tasks.md`); World lesson pages beyond the planned table.

---

# Module 5

**Date:** 10 December 2026 (same wait as Module 4)  
**Auditor:** Grok, same dual lens  
**Scope:** Module 5 lesson plans 1–10, slide-deck structure, Practice (Lessons 1–9), both Quick Builds, assignment and skeleton, Module 5 test and matching answer keys, Module 5 overview, home-page Module 5 panel, Scope and Sequence Module 5 summary, and the Module 5 column of Expectation Coverage.  
**Out of scope:** a live-site crawl (73 steppers in Chromium are recorded in `tasks.md`).

This section adds Module 5 to the audit. It does not revise the original verdict or the Module 1 write-up.

---

## Verdict (Module 5)

Module 5 is a finished, teachable unit: 10 lessons, 14 hours, two Quick Builds, a four-part assignment with a skeleton, a work period, and a 60-mark test that is half code-reading. Labelled clocks add to 75. Lists are written here for the first time, as the thing you split an IP address into.

This is the first module that **needs an open computer on a real network**. The overview says so, Before You Begin already said so, and Lesson 1’s Prepare is “if `l01_whoami.py` fails, talk to IT.” Browser boxes cannot open sockets; real-network programs are shown as code with made-up sample output. That is honest, and it is the constraint a department head has to solve before this unit, not during Lesson 8.

The spiral holds: Module 2’s test plans return for network failures; Module 3’s timing returns as response time; Module 4’s functions return as `time_site()` and `summarize()`. Module 6 is written to open the CSV log this module produces.

Skill Builders, quizzes, and the World lesson *Computer Science + Another Field* remain promised. A Sunday-night teacher can now teach Modules 1–5 if the lab will let Python talk to the network.

---

## What a first-time teacher actually does

### Home and overview

The home page Module 5 panel is **Ready**, 10 lesson rows, Quick Builds on Lessons 4 and 7, assignment row, test row, starts **closed**. Navbar “5. On the Network” no longer says planned.

Overview notes a first-timer needs: check the requirements table with IT; local only (no sockets in the browser); Lesson 8 can be `localhost` if the network forbids servers; no `ping` as admin; netsim slows down when a whole class registers; be a good network citizen (small loops, no scanning). The Skill Builder is still **planned**.

### Lesson 1 — Who Am I on the Network?

Host name, local IP, private versus public, IPv4 versus IPv6. Classroom program versus browser `emscripten`. Do not project a real machine’s output if it reveals a private address you would rather keep. Make: `network_facts.py`, first piece of the assignment.

### Lesson 2 — Lists, Properly

Split an IP into four numbers, show each in binary, hit `IndexError` on purpose. “Most languages call this an array” (A1.5). Lists change; Module 4’s strings did not.

### Lesson 3 — Names to Numbers (DNS)

A list of sites becomes a list of addresses. Parallel lists, linear search (faster searches wait for Module 6). `nslookup` OS tabs. Real lookups are classroom-only.

### Lesson 4 — How Far Away Is That Server?

`socket.create_connection()` as a timing probe that does not need admin rights. Fastest/slowest/average with a loop; `lowest` starts at `times[0]`; `min()`/`max()` after the loop, not instead of it. Make: Speed Log Summary Quick Build.

### Lesson 5 — When the Network Fails

`except` order: `gaierror`, `TimeoutError`, `OSError`. Normal / boundary / bad cases (A4.5). Division by zero and square root of a negative as extra exception work (B3.3). Make: a lookup that never crashes.

### Lesson 6 — Keep a Log

`"w"` versus `"a"`, CSV, timestamps, `newline=""`, heading only once. File writing works in the step-through boxes. Assignment introduced. Toolkit file `network_log.csv` starts here.

### Lesson 7 — Downloading a Web Page

`urllib`, bytes to megabits, `urlparse` versus splitting by hand. The overview’s plan to read the sample-folder generator’s `--download` code is not built; the teacher note points at `l07_download_speed.py` instead. Make: Web Address Splitter Quick Build (`split_url()` returns three values; no-path case is `/`).

### Lesson 8 — Be the Server

`python -m http.server`, ports, firewalls. **Ask IT first.** If classmates cannot reach each other, every student serves `http://localhost:8000/` and the class watches one teacher server. Starter page downloads as HTML (`_quarto.yml` copies `examples/*.html`). Start the server in a folder that holds only that page. No scanning other computers. Make: `port_check.py` on *this* computer’s ports.

The original audit’s watch on Lesson 8 is closed: localhost fallback is on the overview and in At a Glance, not buried in notes.

### Lesson 9 — How the Internet Works

Packets, routers, reassembly, netsim, Mermaid data-flow diagram (B2.4), per-hop delay, distributed computing (D2.1). Netsim: stagger the start or play in pairs. Make: a diagram of the Lesson 7 download’s trip.

### Lesson 10 — Review and work period

Predict-Off, test check-in, 40 minutes. Hand-in: `network_check.py` and `network_log.csv` in the assignment folder, plus copies in `toolkit/`.

### Practice, Quick Builds, assignment, test

**Practice** After Lesson 1–9. Lessons 8 and 9 have no spot-the-mistake section. Lesson 6 `FileNotFoundError` is `[Errno 44]` in the browser and `[Errno 2]` in Thonny.

**Speed Log Summary:** own loop for fastest/slowest/days below target; average 66.29, fastest day 7, slowest day 6, two days below 25.

**Web Address Splitter:** `.find()` and slices, then check against `urlparse`; HTTPS or not; five test addresses.

**Is It Me or the Wi-Fi?** Needs a real network. Part A traces `summarize()` including every-site-failed (index `-1` is the last site). Part B: `is_private`, `time_site` with three `except`s, own-loop summarize, append-mode log. Part C: at least eight tests (private/public, misspelling, `.invalid`, every site failed, log kept across two runs). Part D: a family guide, five checks in order. School networks may block Python’s connections even when the browser works.

**Test:** 75 minutes, 60 marks (tracing 30, concepts 16, write 14). Keys complete, with sample solutions. Off the site.

---

## Alignment with the course’s own rules

| Rule | Module 5 status |
|---|---|
| Read before write | Held. |
| Start deep | Held. This computer’s address, then “is it me or the Wi-Fi?” |
| One new idea at a time | Held. Address, then lists, then DNS, then timing, then exceptions, then files, then download, then serving, then packets. |
| Spiral, not silos | Held. Lists written; linear search previewed; files written for Module 6 to read. |
| Practical first | Held. A troubleshooting tool a family could use. |
| Teacher prompts at first use | Held (host names, private/public, lists and bounds, `.append()`, DNS, parallel lists, linear search, several `except`s, files and modes, CSV, megabits, URLs, ports, firewalls, packets, data-flow diagrams). |
| PRIMM + Review + Check | Held; clocks add to 75. |
| Skill Builder per module | **Not built.** Now through five Ready modules. |
| Two Quick Builds | Built. |
| Work period before the test | Built (Lesson 10). |
| Toolkit thread | `network_check.py` and `network_log.csv`; Module 6 analyzes the log. |
| Open-computers constraint | Named on the overview, Lesson 1 Prepare, Lesson 8 At a Glance, and the assignment. |
| Canadian spelling | Held. |
| No answer keys on the site | Held. No real host names, addresses, or MACs published. |

Scope and Sequence’s Module 5 expectation list omits A4.1 and A4.4, which the overview and lesson tags include. Align them.

---

## Expectation tagging (Module 5)

Overview lists A1.2, A1.5, A1.6, A2.3, A3.1, A3.2, A4.1, A4.4, A4.5, B1.1, B2.4, B3.3, D2.1. A1.5/A1.6 land on Lesson 2, which is the right first-write of lists. A4.5 returns on Lesson 5. B2.4 is a data-flow diagram in Lesson 9, a different representation from Module 3’s program flow chart, which is fair. A4.2 is still silent. Coverage: 37 of 57 taught after this module.

---

## Pedagogy (what to keep)

Lists as octets of an IP address, not as a grocery list.

`min()`/`max()` only after students have written the loop, with the `times[0]` trap made visible.

Every-site-failed as the assignment’s reading problem: `-1` as a sentinel, then as a list index.

Exceptions in a fixed order, each with a suggestion a person could act on.

A CSV they append to, which Module 6 will open: files have a reason.

Localhost as a designed fallback, not an apology.

Netsim slowing down when the class joins at once: the course using its own constraint as the lesson.

---

## First-time teacher risks (Module 5, priority order)

1. **Talk to IT before the unit starts.** Python sockets, DNS, and student servers are the three things a managed lab will block. If they fail, Modules 1–4 still taught a course; this module does not.
2. **Lesson 8 may be localhost-only.** Plan that as the default, and treat classmate-to-classmate as a bonus if IT allows it.
3. **Do not project real host names or addresses.** Made-up sample output is already in the files.
4. **Netsim class load.** Stagger logins or play in pairs; a school copy is MIT-licensed.
5. **Assignment needs the network on the due date.** Have a `.invalid` site and an unplugged-cable test ready so Part C can finish if the WAN is down.
6. **Two files at hand-in** (`network_check.py` and `network_log.csv`) plus toolkit copies.
7. **Practice Lessons 8 and 9 have no spot-the-mistake.** Fine if the Make is the retrieval; say so, or add one each.
8. **Sample-folder `--download` is still unbuilt**; Lesson 7 points at `l07_download_speed.py` instead.
9. **Skill Builder and quizzes still vapour**, now through five Ready modules. World *Computer Science + Another Field* is still a planned row.
10. **Author review** is still open in `tasks.md`.

---

## What is already excellent in Module 5 (do not dilute)

- Browser `emscripten` as the “where does my code run?” callback.
- Private versus public addresses before students ever see a public one.
- Own-loop fastest/slowest before `min()`/`max()`.
- Three `except`s in order, each with a human suggestion.
- Localhost fallback written as the lesson, not a footnote.
- No published real addresses.
- A family troubleshooting guide as Part D.
- Complete teacher-only keys, including sample solutions.

---

## How this updates the original later-module remarks

The original audit asked that Lesson 8’s localhost fallback live on At a Glance, not only in notes. It does, on both the overview and the lesson plan.

The original watch on netsim is in the overview and in Lesson 9 Prepare (stagger, pairs, or host a copy).

Open computers are no longer a red box the teacher can postpone: Module 5 is the unit that uses them. Modules 1–4 still run if files persist and Python is installed, as Before You Begin already said.

---

## Method notes (Module 5)

Reviewed in source: Module 5 overview; Lessons 1–10 plans (At a Glance through clocks and teacher notes); both Quick Builds; assignment and `examples/m05_network_check_skeleton.py`; Module 5 test header; answer-key file list including `solutions/`; home-page Module 5 panel; Scope and Sequence Module 5 block; Expectation Coverage rows that list Module 5 lessons.

Not reviewed in this pass: live rendering of Module 5 steppers (see `tasks.md`: 73 steppers run in Chromium); Module 6 lesson files (reviewed separately below); World lesson pages beyond the planned table.

# Module 6

**Date:** 11 December 2026  
**Auditor:** Grok, same dual lens  
**Scope:** The uncommitted Module 6 experiment: overview switched to the 2026-12-10 in-progress pattern, Lesson 1 (*What's in This Folder?*) as a full 75-minute period (plan, slides, ten example programs, After Lesson 1 practice, answer keys and Make solution), home panel, navbar, Module 6 sidebar, Expectation Coverage rows, and the `tasks.md` author-review checklist.  
**Out of scope:** Lessons 2–12, Quick Builds, the assignment, the test, and the Skill Builder (none of these exist yet). This is not a live-site crawl. Programs and Chromium steppers were not re-run in this pass; the author’s run log is taken as given.

This section adds the Module 6 Lesson 1 experiment to the audit. It does not revise the original verdict or the Module 1–5 write-ups.

This slice was generated with a cheaper Claude Code model as a quota experiment. The question for this pass is whether Lesson 1 meets the Module 1–5 bar, not whether Module 6 is finished.

---

## Verdict (Module 6, Lesson 1 only)

The cheaper model matched the Module 5 Lesson 1 bar. A Sunday-night teacher can walk into this period with a 75-minute script, slides with speaker notes, classroom-only programs that read a real folder, browser step-throughs copied from that folder, honest notes about Pyodide, a Make that starts from `l01_file_details.py`, practice that opens with reading, and complete teacher-only keys. That is the course’s own Lesson 1 package.

The rest of the module is still a plan: Lessons 2–12, both Quick Builds, Folder Detective, the test, and the Skill Builder are unwritten. The in-progress navigation is honest about that. Coverage stays 37 of 57 taught, because C2.1 was already taught in Module 1 Lesson 6.

Continue to Lesson 2 (the Extension Report Quick Build) on this model. The quality drop that would have stopped the experiment is not here.

---

## What a first-time teacher actually does

### Home, navbar, overview, sidebar

The home Module 6 panel is **In progress**, “1 of 11 lessons”, one lesson row, starts **closed**. The badge uses the same neutral class as Planned, which is the 2026-12-10 decision, not a slip. Navbar: “6. Data Detective (in progress)”. Sidebar lists only written pages: overview, Lesson 1 plan, Lesson 1 slides, course folder, practice. “Lesson 1 plan” matches Modules 1–5.

Overview: In progress callout, Lessons Written So Far (Lesson 1 row with plan / slides / practice), Planned Lessons from 2–12, Assignment and Practising still marked planned, with a line pointing teachers at the Lesson 1 practice. Last written lesson names Lesson 2 in plain text, with no link.

“1 of 11 lessons” counts L1–L11. Planned Lesson 12 is the test, so the home count matches how Modules 1–5 count periods.

### Lesson 1 — What's in This Folder?

Clocks: Review 5, Teach 15, Predict 10, Investigate 25, Modify 5, Make 10, Check 5. They add to 75.

Students rebuild `sample-folder` with `--reset` and seed 2026 (156 files, 6.9 MB), read how the 300-line tool decides what it may delete (the `.sample-folder` marker), then list it with `os.scandir()`. Hidden files, sizes in KB (1 KB = 1000), timestamps as seconds since 1970, ages by subtraction, a paper tidy-up with no moves, a units bug that looks believable, and a relative-path crash.

Real-folder programs (`l01_scan_folder.py`, `l01_file_details.py`) are code blocks with output pasted from a real run. Step-throughs use names, sizes, and timestamps copied from that listing. The browser cell lists `/home/pyodide` with `.matplotlib` and `.ipython`, then `Sample folder? False`. Dates are not converted in the browser (UTC); ages are `(now - stamp) // (60 * 60 * 24)`. Program B’s `FileNotFoundError` is on line 5 in both places; the path and errno differ (`[Errno 44]` vs `[Errno 2]`), and the plan says so, as Module 1 Lesson 6 did.

Make: `list_folder.py` from `l01_file_details.py`; one `part =` line; files with one-decimal KB and date; folders as `[folder]`; names appended; count after the loop; never mutates. Run on `downloads` (13 files), `music` (9), `projects` (13 files plus `report-card`). Extension: dry-run `Would archive` over 400 KB.

Teacher prompts at first use: the sample-folder tool in Module 6, `expanduser("~")`, `os.scandir()`, sizes and timestamps, read-only programs and dry runs. Prepare names security software, persistence, and IT before the unit, not on the day. Teacher notes cover OneDrive changing dates, listing order, folder `st_size` not meaning contents, USB path, and `os.walk()` as an early-finisher extension.

Slides follow the plan: OS build command on the slide (Windows in parentheses), speaker notes with the prompts and the tool-reading answers, the same four steppers, the Modify cell, Make checklist, exit ticket.

### Practice, keys, coverage

**Practice** After Lesson 1 only: Read and predict, Spot the mistake, Code files. No Modify and no extra Make. Module 5 Lesson 1’s practice had both; this lesson already ran Modify in class. The spot-the-mistake is three names against two sizes (`IndexError` on line 5), and the last question asks why that cannot happen when both lists are built in one `os.scandir()` loop.

**Keys** off the site, listed in `answer-keys/README.md`. Sample output is from Python 3.11 on seed 2026. Order is not marked. Practice answers include the IndexError and the parallel-list reason.

**Coverage:** 37 of 57 taught, 57 of 57 planned, no mismatches. Lesson 1 tags A1.6, A3.1, A4.1, A4.4, C2.1. Overview Expectations gained A3.1 and A4.1 (same pattern as Module 5). Planned Lesson 4 gained A3.2 so the coverage script would not flag an overview code with no lesson. Scope and Sequence’s Module 6 list still omits A3.1 and A4.1.

Practice YAML tags A1.6, A4.1, A4.4 only. That under-tagging of worksheets is the same AGENTS.md gap as earlier modules.

---

## Alignment with the course’s own rules

| Rule | Module 6 Lesson 1 status |
|---|---|
| Read before write | Held. Tool first, then `scandir`, then copied listings, then Make. |
| Start deep | Held. A 156-file messy folder and a real “where did the space go?” question. |
| One new idea at a time | Held for a first period: list a folder; counting and top-ten wait for Lessons 2–3. |
| Spiral, not silos | Held. Module 1 paths and the sample folder; Module 5 lists, `"w"`/`"a"`, and `strftime`; C2.1 returns. |
| Practical first | Held. A listing tool, then a paper plan, then a dry-run extension. |
| Teacher prompts at first use | Held. |
| PRIMM + Review + Check | Held; clocks add to 75. |
| Skill Builder per module | **Not built.** Still vapour through five Ready modules plus this start. |
| Two Quick Builds | Planned (Lesson 2 and Lesson 5). |
| Work period before the test | Planned (Lesson 11). |
| Toolkit thread | Planned (`folder_detective.py`, `backup.py`). Lesson 1’s `list_folder.py` is the first piece. |
| Open-computers constraint | Named: files must persist; security software may flag a 156-file walk. |
| Canadian spelling | Held. |
| No answer keys on the site | Held. Lesson names the folder in plain text. |
| Partly-written module pattern | Held (decision 2026-12-10). |

`--download` is still unbuilt. This lesson does not mention it, which is the right choice until the flag exists.

---

## Pedagogy (what to keep)

The marker file as the only `[file]` at the top of `sample-folder`: the program sees what the file browser hides.

A date as evidence, not proof: `apply_dates()` runs after writing because writing changes the date.

`// 1000` hiding 165 bytes as `0 KB`, then Modify restoring the decimal and labelling true empties.

The hours-instead-of-days bug: 33,666 days is obvious; 50 days on a log is the dangerous one.

Relative `sample-folder` versus `expanduser("~")`: Module 1 Lesson 6’s current-folder lesson paid off.

Read-only as a first-use prompt, with a dry run as the safe habit, before any later lesson copies or archives.

Seed 2026 for the whole class today; per-student seeds left for the assignment.

---

## First-time teacher risks (Module 6 Lesson 1, priority order)

1. **Teach is 15 minutes for a terminal rebuild, a 300-line tool, and `scandir`.** Students who already built the folder in Module 1 Lesson 6 still `--reset`. Budget the tool-reading questions; do not wait for everyone to finish the 300 lines.
2. **Make is 10 minutes for three folders.** Starting from `l01_file_details.py` is the scaffold that makes it possible. Have the three expected counts ready (13 / 9 / 13 plus one folder).
3. **USB and OneDrive paths.** Classroom programs build from `os.path.expanduser("~")` and assume `ics3u` is in the home folder. Teacher notes say USB students change the one `folder =` line; the Make’s “one line” is `part = "downloads"`, which still joins onto home. USB and network-drive students need the *home / join* lines changed, not only `part`.
4. **Security software may quarantine the generator or the scan.** Take the requirements table to IT before the unit. Do not ask students to turn protection off.
5. **Do not mark listing order.** Windows often looks alphabetical; macOS and Linux often do not.
6. **Practice has no Modify.** Fine if class Modify was the retrieval; say so, or add a short one when Lesson 2’s practice is written.
7. **Scope and Sequence still omits A3.1 and A4.1** that the overview now lists. Align them when convenient, as with Module 5.
8. **How Module 6 Fits** says Next is Module 7, then the World lesson *Where Next?* before Module 7. A first-timer has to pause. The World overview already places *Where Next?* after Module 6.
9. **Skill Builder, quizzes, and `--download` remain vapour.** Unrelated to this experiment, still true of the year.
10. **Author review** in `tasks.md` is still open, including the published home panel after a push.

---

## What is already excellent in this experiment (do not dilute)

- In-progress navigation that matches the recorded decision, including Next as plain text.
- Classroom-only real-folder programs versus copied listings in the browser, with the empty-home assumption corrected.
- Ages by timestamp subtraction so the stepper is timezone-safe.
- Sample output pasted from a real seed-2026 run.
- Keys that refuse to mark order.
- The believable-wrong-answer beat on Program A.
- Coverage patched so A3.2 is planned on Lesson 4 instead of left as a silent overview code.
- No `--download` mention while the flag does not exist.

---

## How this updates the original later-module remarks

The original audit treated Module 6 as a plan: folder detective, top ten, backup with hashes, Module 5 log, lab power bill. That plan is still the plan. Lesson 1 is the first period of it, and it opens on the sample folder Module 1 Lesson 6 already built.

The original watch on open computers now has a file-persistence and antivirus version, which is the right constraint for this unit.

---

## Experiment note (cheaper model)

On this slice the cheaper Claude Code model produced the same kind of work as Modules 1–5: PRIMM clocks that add to 75, first-use prompts, browser honesty, real sample output, keys off the site, in-progress navigation, coverage with no mismatches. The nits above are the same class of nits as Module 5 Lesson 1 (tight Teach, thinner practice, Scope and Sequence lagging the overview tags). They are not a quality drop that would justify going back to the more expensive model for Lesson 2.

---

## Method notes (Module 6)

Reviewed in source: Module 6 overview; Lesson 1 plan (At a Glance through clocks and teacher notes); Lesson 1 slides (structure and speaker notes); After Lesson 1 practice; all ten `examples/l01_*.py` files and `answer-keys/.../solutions/list_folder.py`; lesson and practice answer keys; home-page Module 6 panel and badge CSS; navbar and Module 6 sidebar in `_quarto.yml`; Expectation Coverage rows for A1.6, A3.1, A4.1, A4.4, C2.1; `tasks.md` Module 6 Lesson 1 checklist; `decisions.md` partly-written-module pattern.

Not reviewed in this pass: re-running the ten programs or the Chromium steppers (author’s 2026-12-11 log: all ten ran on Python 3.11.4 against a default-seed folder; 8 steppers match CPython exactly; 2 show the intended path/errno browser difference; render clean; 146-page link check with 0 problems and 0 links to answer keys); Lessons 2–12; Quick Builds; assignment; test; World lesson pages.
)
