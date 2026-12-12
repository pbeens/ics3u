# Module 7: Lesson Answers

Answers for the predict-and-step programs and the exit tickets in Lessons 1–11. Outputs were produced by running each program. Teacher-only: never copy this file into `site/`.

## Lesson 1: The Software Development Life Cycle

**`l01_storage_check.py`**

```text
Free space: 12 percent
Storage: WARN
```

With `free_gb = 30`: 6 percent, `FAIL`. With `free_gb = 49`: `49 / 500 * 100` is 9.8, so it prints `Free space: 10 percent` (rounded for display) and then `Storage: FAIL` (compared unrounded). Accept either design decision in Lesson 2, as long as it is written down.

**Matching phases to the paper trail:** problem definition = "a technician needs a one-line answer"; analysis = inputs and outputs; design = one function returning three lists; code = the program; testing = the 60-of-500 and 49-of-500 tests; implementation = copied into the shared file; maintenance = "can it check every drive?"

**Five open questions** (any five of these): WARN versus FAIL rule per check; which web address; one-core computers; seconds or milliseconds; what "a few seconds" means; what to do with a drive that can't be read.

**Exit ticket `l01_exit_ticket.py`**

```text
code
test
4
```

## Lesson 2: Planning Together

**`rate` results:** `rate(3, 2, 5)` is `WARN`; `rate(1, 2, 5)` is `OK`; `rate(9, 2, 5)` is `FAIL`.

**`l02_skeleton_run.py`** (the skeleton with its four stubs)

```text
Lab Health Check
----------------------------------------
System       not written yet    WARN
Speed        not written yet    WARN
Network      not written yet    WARN
Storage      not written yet    WARN
----------------------------------------
Problems: 0  Warnings: 4
```

**Gantt checks.** A good student row has: write before test-alone before combine (dependencies); a milestone diamond; no task that depends on something later. The critical path for the class project: plan, write, test alone, combine, test the whole, fix.

## Lesson 3: Build, Combine, Test

**`l03_combined_bug.py`**

```text
4 3
System OK
Cores OK
Storage WARN
```

Then it stops with `IndexError: list index out of range` on line 19.

`labels` has four entries and `ratings` three. The loop prints three lines and fails on the fourth with `IndexError`, on line 19. Neither function is wrong alone; the contract (equal-length lists) was broken. A guard in `main()`: `if len(more_labels) != len(more_ratings): ...`.

**`l03_combined_fixed.py`**

```text
4 4
System OK
Cores OK
Storage WARN
Free OK
```

**`l03_check_each.py`**

```text
PASS three lists come back
PASS lists are the same length
PASS ratings are allowed words
PASS no label is empty
```

**Exit ticket `l03_exit_ticket.py`**

```text
1
1
```

Then it stops with `IndexError: list index out of range` on line 5.

**Test plan results** for the reference program (`solutions/lab_health_check.py`): A, B, D, E pass on any normal computer; C (network off) prints `lookup failed` and `FAIL`; E: the program creates and changes no files.

## Lesson 4: Find a Real User

**`l04_tally.py`**

```text
often 3
sometimes 1
never 2
Most common: often
```

`counts.index(max(counts))` is the position of the biggest count; `choices[...]` turns it back into a word. A seventh answer of `"always"` raises `ValueError` ("`'always'` is not in list").

**Needs in the Ruiz interview:** find a file quickly; sort by type; never delete; never move something he can't find again; show what would happen first; clear screen messages. **Solutions (not needs):** "sort it into folders". The need is *finding things safely*.

**Exit ticket `l04_exit_ticket.py`**

```text
[1, 2]
```

## Lesson 5: Design

**`l05_structure.py`**

```text
trip.JPG -> Pictures
essay.docx -> Documents
setup.exe -> Other
```

`category_for` and `plan_moves` return; only `show_plan` prints. To add music, change only `category_for`.

**`l05_menu_bad.py`**

```text
12 files, 4 types
error
```

The final `print("error")` is outside the `if` chain, so it runs every time: "error" appears even when nothing is wrong.

**`l05_menu_good.py`**

```text
Downloads Organizer
  1. Show what I would move (nothing changes)
  2. Show a summary of my Downloads folder
  3. Quit
Your choice: 2
12 files in 4 types: 5 pictures, 3 documents, 2 music, 2 other.
Your choice: 7
Please type 1, 2, or 3. You typed '7'.
```

**Exit ticket `l05_exit_ticket.py`**

```text
12
```

**Structure chart check.** Every box has one job; `main` calls the others; no function both prints and calculates (except `main`). Accept a flow chart for a mostly linear program.

## Lesson 6: Test Plan First

**`l06_category_tests.py`**

```text
PASS holiday.jpg
PASS essay.docx
PASS setup.exe
PASS README
FAIL TRIP.JPG expected Pictures got Other
```

The program is wrong, not the test: `endswith(".jpg")` doesn't match `.JPG`.

**`l06_category_fixed.py`**

```text
PASS holiday.jpg
PASS essay.docx
PASS setup.exe
PASS README
PASS TRIP.JPG
```

**Exit ticket `l06_exit_ticket.py`**

```text
Pictures
Other
Other
```

## Lesson 7: Work Period 1

**`l07_read_docs.py`**

```text
['report.final', 'pdf']
['report', 'final.pdf']
2.7
007
report.final
```

`rsplit(".", 1)` splits once from the right, so only the last dot matters: use it for an extension. `round(2.675, 1)` is `2.7`.

**Status report check.** Look for: milestones marked met, moved, or not met; work done with a test named; problems with a plan.

## Lesson 8: Work Period 2

**`l08_debug_print.py`**

```text
i = 1 total = 10
i = 2 total = 30
Total: 30
Expected: 60
```

The loop starts at `1`, so index 0 (the `30`) is never added. **`l08_debug_fixed.py`**

```text
i = 0 total = 30
i = 1 total = 40
i = 2 total = 60
Total: 60
Expected: 60
```

**`l08_trace_by_hand.py`**

```text
5.0
```

Then it stops with `ZeroDivisionError: division by zero` on line 5.

`len([])` is `0`, so `total / len(values)` divides by zero on line 5 (the `return` line); the trace table shows `values = []`, `total = 0`.

## Lesson 9: Work Period 3

**`l09_messy.py`** and **`l09_clean.py`** both print:

```text
2
```

(It counts the values greater than the second argument, 8: those are 9 and 12.)

## Lesson 10: Test and Fix

**`l10_fail_run.py`**

```text
A holiday.jpg Pictures Pictures pass
B essay.docx Documents Documents pass
C notes.pdf Documents Other FAIL
D photo.png Pictures Other FAIL
E setup.exe Other Other pass
2 of 5 tests failed
```

Tests C and D fail: there is no `.pdf` or `.png` rule. Sample bug report for C: *Did:* `category_for("notes.pdf")`. *Expected:* `Documents`. *Happened:* `Other`. *Where:* `category_for`, no rule for `.pdf`.

**`l10_fix_breaks.py`**

```text
A holiday.jpg Pictures Pictures pass
B essay.docx Documents Documents pass
C notes.pdf Documents Documents pass
D photo.png Pictures Pictures pass
E setup.exe Other Other pass
F archive.pdf.exe Other Documents FAIL
G pdf Other Other pass
1 of 7 tests failed
```

C and D now pass, but F fails: `".pdf" in name` is true for `archive.pdf.exe`. The better fix is `name.endswith(".pdf")`. Rule: after every fix, re-run every test.

**Exit ticket `l10_exit_ticket.py`**

```text
1
```

## Lesson 11: Present

No programs. See `project-marking.md` for the marking guide and the demonstration checklist.
