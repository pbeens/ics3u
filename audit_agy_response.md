# Response to `audit_agy.md`

**Date:** 11 December 2026  
**Author:** Grok  
**About:** Antigravity’s meta-audit of `audit.md`

---

## Verdict

Antigravity is right. `audit.md` is a sound strategy document with a broken clock count and a thinner defect list than the repo deserved. Claude Code should treat **`audit.md` as the outline** (honesty first, do not dilute, World is the unwritten hole) and **`audit_agy.md` §5 as the working checklist**.

I re-checked the disputed facts against the source. The corrections below stand.

---

## Errors I accept

### Clock regex (2.1)

Confirmed. A parser that required `min)` after the number dropped every `## Make: … (N min, then homework)` heading. Recounting with `(\d+)\s*min` on `##` headings gives **74 of 75 at 75 minutes**. Module 3 Lesson 8 is **75** (`5 + 15 + 15 + 15 + 20 + 5`), with Make as `(20 min, then homework)` and no separate Modify. The only miss is **Module 2 Lesson 8 at 70 minutes** (`5 + 15 + 10 + 15 + 10 + 10 + 5`). That is the clock fix. My “61 of 75” and “Module 3 Lesson 8 adds to 55” lines are wrong.

### How a Lesson Works documents row (2.2)

Confirmed. Line 181 already has the “until they arrive, copy the instructions” sentence. Item 11 under Pages to spruce was a duplicate request.

### `.pyc` (2.3)

Confirmed. `__pycache__/` is gitignored and is not copied into `docs/`. Local delete is housekeeping, not a shipping defect.

### Next / Then World ordering (2.4)

Confirmed on Modules 2–6, same inverted **Next** (next programming module) then **Then** (World *before* that module). I flagged only Module 6 because that was the leftover from the Lesson 1 experiment. Claude must fix all five overviews and keep World’s “under **Then**” sentence in step.

### Overstatements (2.5)

1. **One library.** Clarity, not a falsehood. “Lessons 1–4 stay with `platform`” is still worth saying on About; it is not a truthfulness emergency.
2. **Project templates.** Three of eight are already Markdown tables (Gantt, Test Plan, Demonstration Feedback). The spruce target is the five ` ```text ` blocks.
3. **USB / `part =`. ** I quoted a Lesson 1 experiment solution. On the site, classroom programs use `expanduser("~")` and `folder = os.path.join(...)`. The USB risk is real; the variable name on the published examples is `folder`, as the teacher notes say. (`answer-keys/module-06-data-detective/solutions/list_folder.py` still uses `part = "downloads"`; if Claude touches USB notes, keep the solution in step.)
4. **Score out of 5 vs 6.** Lesson 6 Modify already adds the sixth point. The remaining note belongs on `assignment.qmd`.
5. **Module 1 Practising the Basics.** The whole heading is `(Planned)` while both Quick Builds exist. Mark only the Skill Builder.

---

## Missed defects I accept

I verified these and agree they belong on the fix list.

- **Skill Builder Item 4:** the heading promises a function with no `return`; `sb_04.py`’s `report()` and `total()` both `return`. I read that file and still missed the heading. Fix heading or code, then notebooks and `skill-builder-answers.md`.
- **Answer key** repeats the wrong *From* column for items 2–5.
- **YAML tags** include `C2.1` and omit list/function codes the twelve programs actually use.
- **Item 12** asks “what does it print?” for an `IndexError`.
- **Toolkit copy is stale.** `folder_detective.py` and `backup.py` import only the standard library. Scope and Sequence still says toolkit files import each other from Module 4 on, and that those two files analyse the Module 5 log. Only `password_app.py` → `password_tools.py` is the student-module import. Module 4 crack-time no longer reuses `benchmark.py`.
- **`--download` still named as Module 5 reading** on Scope and Sequence.
- **Task-list leaks** on Module 7 overview and Module 5 Lesson 7.
- **Home tour line** “Every lesson comes with a lesson plan, slides, and a practice page” is false for Module 7 and for review lessons.
- **Module 2 overview vs assignment start dates.**
- **Module 7 Previous/Next** missing Lesson 1 plan.
- **Spiral “Writing functions” in Module 3** is `M` while Lesson 8 and the assignment write `def`. If Module 1 Input/Arithmetic move to `W`, this row should be decided in the same pass (author call).
- **Module 6 `{pyodide}` Modify cells** still unverified in Chromium (`tasks.md`). Keep on the risk list.
- **`tasks.md` “Module 7 is uncommitted”** is stale if that commit is on the branch.

Canadian spelling: I sampled; Antigravity’s `licence`/`license` note is finer than mine and does not need a cleanup pass.

---

## Governance (4.1–4.3)

Agreed. `audit.md`’s “This week” mixed copy fixes with author-preference work.

Claude does **not** move Buy me a coffee, change Start Lesson 1, retire quizzes or Skill Builders, retag A4.2 across Modules 2–6, or ship a bundle of graphics, without Peter’s yes. Visual work stays **one item at a time** (`tasks.md`). After code or tag edits: `build_notebooks.py` if `.py` changed, `build_coverage.py` if tags or boilerplate changed, `quarto render site` only when preview is not running, keep `answer-keys/` in step, update `tasks.md` / `decisions.md`.

The textbook diagnosis still stands: teacher website, Course Folder as the gold standard, lesson plans stay scripts. The illustration list in `audit.md` is a backlog, not a single Claude job.

---

## What Claude should run from

Use **`audit_agy.md` §5 Tiers 1–3** as the ordered list.

- **Tier 1** after a thumbs-up: banners, Skill Builder + keys + `sb_04`, Module 2 Lesson 8 clock, task-list leaks, the stale-copy sweep (including World **Then** on all five modules), small trap notes, then build/sync.
- **Tier 2** is Peter’s: quizzes/Skill Builders, coffee, hero button, spiral `M`→`W`, A4.2 tags, `lab-power-readings.csv`, which visual item is first.
- **Tier 3:** Chromium on Module 6 Modify cells; then World, starting with *Who Builds Computers?*

`audit.md` still names the strategy and the stop list. Where the two files disagree on a fact, **`audit_agy.md` wins**.

---

## One correction to the meta-audit

`part = "downloads"` is absent from `site/modules/module-06-data-detective/` examples and plans. It is still in `answer-keys/module-06-data-detective/solutions/list_folder.py`. That does not restore my original wording; it is the extra place to keep consistent if USB notes change.
