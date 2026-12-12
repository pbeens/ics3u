# Module 7: Project Marking Guide

Teacher-only. The student rubric is on the project page of the site (`assignment.qmd`); this guide adds weights, evidence to look for, and common problems. The project is part of the final 30%.

## Suggested Weighting

| Category | Evidence | Weight |
|---|---|---|
| **Knowledge** | Specification, design page | 20 |
| **Application** | The program, run on your test data and on a bad input | 35 |
| **Thinking** | Test plan and results, bug reports, status reports | 30 |
| **Communication** | Code conventions, user guide, demonstration | 15 |
| **Total** | | **100** |

Convert each category's level (1 to 4) with your usual scale. Adjust the weights to your school's board policy; the course does not require these numbers.

## What to Look for, by Deliverable

**Specification (Lesson 4).** The user is a person. The interview questions include open questions and at least one "why". Each "must" is testable (you could write a test for it). There is a "must not" and a "not required". If the "musts" are all adjectives ("easy to use"), it is Level 1–2.

**Design page (Lesson 5).** One job per box; a line means "calls". Every "must" has a function. The screen sketch includes an error message. The one-sentence descriptions say what each function takes and returns.

**Test plan (Lesson 6) and results (Lesson 10).** At least eight tests, covering ordinary, edge, and bad input (A4.5). Expected results were written before the code: check dates, or ask the student when the expected column was written. Actual results are real (not copied from expected). A failing test with a bug report is *better* evidence than eight passes.

**Status reports (Lessons 7 to 10, final).** Each has: milestones (met, moved, or not met), work done with a test, work outstanding, problems, plan. A report with no problems in all five periods is a flag. A slipped milestone reported honestly with a changed plan is Level 4 thinking (B4.6).

**The program.** Run it on a normal case, an edge case, and a bad input. Check: never crashes on bad input; read-only or dry-run where files are involved; names are meaningful; docstrings; constants; no repeated code; messages a first-time user can follow (B2.5). Check that code from documentation or other people is credited in a comment (C3.2).

**User guide.** A stranger could run the program from the guide alone. It has the exact steps, an example, what each choice means, what to do when something goes wrong, and known problems.

**Demonstration.** About two minutes: the user and problem; the main job running; one error message; the design in one breath; test results and one open bug; what is next. Check the feedback the student gave to others for one specific strength and one question each.

## Common Problems

- **No real user.** The "user" is "anyone". Ask: "Who will you show it to by Lesson 11?"
- **Over-promising.** A specification with ten "musts" in six periods. Cut to the three that matter and move the rest to "not required".
- **Tests written after the code.** The expected column equals the output exactly, including odd formatting. Ask for the specification line that justifies each expected result.
- **A program that changes files without a dry run.** Don't run it on a real folder. Ask for a dry-run mode first.
- **Status reports written the night before.** All five in one handwriting, one pen, same day. Accept late honest reports; don't accept invented ones.
- **Pairs.** Check each student's own status reports and the note of who wrote which function.

## Class Project (Lessons 1–3)

Not marked as a separate product. Check: problem definition and acceptance criteria (Lesson 1), the Gantt row and pseudocode (Lesson 2), and the team's function and recorded test of it (Lesson 3). The reference program is in `solutions/lab_health_check.py`.

**The integration bug** (Lesson 3) is `l03_combined_bug.py`: the storage function returns two labels and one rating. A strong student explains that each function looks correct alone and that the *contract* is broken.

## Demonstration Checklist (copy for each presenter)

| Item | ✔ |
|---|---|
| Names the user and the problem in one sentence | |
| Runs the program doing its main job | |
| Shows one error message | |
| Explains the design in plain language | |
| Reports how many tests passed, and one open bug | |
| Says what they would add first | |
| Within about two minutes | |
