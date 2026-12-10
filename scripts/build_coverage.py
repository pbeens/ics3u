"""
Build site/expectation-coverage.qmd: a compliance chart showing where every
ICS3U specific expectation is addressed (one column per module).

Sources (nothing is typed by hand):
- Expectation codes, strand and group titles, and wording:
  references/official-curriculum/ics3u-expectations.md
- Planned coverage: the "**Expectations:**" line on each module overview
  (site/modules/*/index.qmd).
- Taught coverage: the "**Expectations:**" line on each lesson plan
  (site/modules/*/lesson-NN-*.qmd, slides excluded).
- Planned lessons: codes in brackets in the "Planned Lessons" table of a module
  overview, for every lesson that has no lesson plan yet (Computer Science in
  the World uses "After Module N" rows instead of numbers). A module can be
  written a few lessons at a time: written lessons show as links, the rest
  stay grey.
- Short summaries: references/official-curriculum/ics3u-expectation-summaries.md
  (the project's own labels, not Ministry wording).

A module counts as "built" once it has lesson plans. The script also prints
mismatches (a lesson tags an expectation its module overview does not list,
or a built module lists one that neither a lesson plan nor a planned lesson
tags) and checks that every expectation is planned somewhere.

Run after changing any expectation tags:

    python3 scripts/build_coverage.py
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTATIONS = ROOT / "references" / "official-curriculum" / "ics3u-expectations.md"
MODULES = ROOT / "site" / "modules"
SUMMARIES = ROOT / "references" / "official-curriculum" / "ics3u-expectation-summaries.md"
OUT = ROOT / "site" / "expectation-coverage.qmd"

# Column order: Modules 1-7, then Computer Science in the World.
COLUMNS = [
    ("module-01-about-this-computer", "M1"),
    ("module-02-spec-checker", "M2"),
    ("module-03-benchmark-lab", "M3"),
    ("module-04-passwords-and-secret-messages", "M4"),
    ("module-05-on-the-network", "M5"),
    ("module-06-data-detective", "M6"),
    ("module-07-software-project", "M7"),
    ("computer-science-in-the-world", "World"),
]

CODE = re.compile(r"\b[A-D][1-4]\.[1-9]\b")


def read_expectations():
    """
    Return a list of strands: (strand title, [(group title, [(code, text)])]).
    """
    strands = []
    for line in EXPECTATIONS.read_text(encoding="utf-8").splitlines():
        if m := re.match(r"## ([A-D])\. (.+)", line):
            strands.append((f"{m[1]}. {m[2]}", []))
        elif m := re.match(r"#### ([A-D][1-4])\. (.+)", line):
            strands[-1][1].append((f"{m[1]}. {m[2]}", []))
        elif m := re.match(r"- \*\*([A-D][1-4]\.[1-9])\*\* (.+)", line):
            strands[-1][1][-1][1].append((m[1], m[2]))
    return strands


def read_summaries():
    """
    Return {code: short summary} from the summaries table.
    """
    rows = re.findall(r"^\| ([A-D][1-4]\.[1-9]) \| (.+?) \|$",
                      SUMMARIES.read_text(encoding="utf-8"), re.M)
    return dict(rows)


def planned_lessons(index):
    """
    Return [(label, codes)] from a module overview's planned-lesson table.
    Numbered rows ("3. Title") give "L3"; "After Module 2" rows give "after M2".
    """
    lessons, in_section = [], False
    for line in index.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            in_section = line.startswith("## Planned Lessons") or line.startswith("## Lessons")
            continue
        if not in_section or not line.startswith("|") or line.startswith("|---"):
            continue
        first = line.split("|")[1].strip()
        if m := re.match(r"(\d+)\.", first):
            label = f"L{m[1]}"
        elif m := re.match(r"After Module (\d+)", first):
            label = f"after M{m[1]}"
        else:
            continue
        lessons.append((label, set(CODE.findall(line))))
    return lessons


def tagged_codes(path):
    """
    Return the set of codes on the page's "**Expectations:**" line.
    """
    for line in path.read_text(encoding="utf-8").splitlines():
        if "**Expectations:**" in line:
            after = line.split("**Expectations:**", 1)[1]
            return set(CODE.findall(after.split("·")[0]))
    return set()


def lesson_number(path):
    """
    Return the lesson number from a file name like lesson-03-....qmd.
    """
    return int(path.name.split("-")[1])


def main():
    """
    Read the sources, write the coverage page, and report problems.
    """
    strands = read_expectations()
    all_codes = [c for _, groups in strands for _, items in groups for c, _ in items]

    summaries = read_summaries()
    missing = [c for c in all_codes if c not in summaries]
    if missing:
        raise SystemExit(f"No summary for {', '.join(missing)} in {SUMMARIES.name}")
    planned = {}   # column -> set of codes from the module overview
    upcoming = {}  # column -> {code: [planned lesson labels]} for unbuilt modules
    taught = {}    # column -> {code: [(lesson number, href)]}
    built = set()
    problems = []
    for folder, col in COLUMNS:
        mod = MODULES / folder
        planned[col] = tagged_codes(mod / "index.qmd")
        taught[col] = {}
        lessons = sorted(p for p in mod.glob("lesson-[0-9][0-9]-*.qmd") if not p.stem.endswith("-slides"))
        if lessons:
            built.add(col)
        for lesson in lessons:
            href = f"modules/{folder}/{lesson.name}"
            for code in sorted(tagged_codes(lesson)):
                taught[col].setdefault(code, []).append((lesson_number(lesson), href))
                if code not in planned[col]:
                    problems.append(f"{col} Lesson {lesson_number(lesson)} tags {code}, not listed on the module overview")
        upcoming[col] = {}
        # Planned rows for lessons not yet written still count, so a module
        # can be built a few lessons at a time.
        written = {f"L{lesson_number(p)}" for p in lessons}
        for label, codes in planned_lessons(mod / "index.qmd"):
            if label in written:
                continue
            for code in sorted(codes):
                upcoming[col].setdefault(code, []).append(label)
                if code not in planned[col]:
                    problems.append(f"{col} planned {label} tags {code}, not listed on the module overview")
        if col in built:
            for code in sorted(planned[col] - set(taught[col]) - set(upcoming[col])):
                problems.append(f"{col} overview lists {code}, but no lesson plan tags it")

    unplanned = [c for c in all_codes if not any(c in planned[col] for _, col in COLUMNS)]
    problems += [f"{c} is not planned in any module" for c in unplanned]
    n_taught = sum(1 for c in all_codes if any(c in taught[col] for col in built))

    def cell(col, code):
        if code in taught[col]:
            done = ", ".join(f"[L{n}]({href})" for n, href in taught[col][code])
            if code in upcoming[col]:
                done += ", [" + ", ".join(upcoming[col][code]) + "]{.planned}"
            return done
        if code in upcoming[col]:
            return "[" + ", ".join(upcoming[col][code]) + "]{.planned}"
        if code in planned[col]:
            return "[planned]{.planned}" if col not in built else "**not yet tagged**"
        return ""

    out = [
        "---",
        'title: "Expectation Coverage"',
        'subtitle: "Where every ICS3U specific expectation is addressed"',
        "toc: true",
        "---",
        "",
        "<!-- Generated by scripts/build_coverage.py. Do not edit by hand: change the",
        "     expectation tags on lesson plans or module overviews, then rerun the script. -->",
        "",
        "::: {.callout-note appearance=\"simple\"}",
        "**For teachers and administrators.** This chart shows where each of the "
        f"{len(all_codes)} specific expectations is addressed. In built modules, links name the "
        "lessons that teach it (L1 is Lesson 1). In modules still being written, grey entries "
        "are planned lessons from each module overview, or **planned** where the module has no lesson list yet; "
        "both follow the [Scope and Sequence](scope-and-sequence.qmd). "
        "Assignments, Quick Builds, and tests also assess these expectations; see each module overview.",
        ":::",
        "",
        f"**Taught in built lessons so far:** {n_taught} of {len(all_codes)} · "
        f"**Planned across the course:** {len(all_codes) - len(unplanned)} of {len(all_codes)}",
        "",
        "Summaries are this course's own short labels; the full wording is in the Ontario curriculum document "
        "(*The Ontario Curriculum, Grades 10 to 12: Computer Studies*, 2008, pages 39–46).",
        "",
    ]
    header = "| Code | Expectation (summary) | " + " | ".join(c for _, c in COLUMNS) + " |"
    rule = "|---|---|" + "|".join(":-:" for _ in COLUMNS) + "|"
    for strand, groups in strands:
        out += [f"## {strand}", ""]
        for group, items in groups:
            out += [f"### {group}", "", "::: {.coverage-table}", "", header, rule]
            for code, text in items:
                out.append(f"| **{code}** | {summaries[code]} | " + " | ".join(cell(col, code) for _, col in COLUMNS) + " |")
            out += ["", ":::", ""]
    out += [
        "## Previous and Next {.unlisted}",
        "",
        "[← Scope and Sequence](scope-and-sequence.qmd) · [Set Up Your Course Folder →](course-folder.qmd)",
        "",
    ]
    OUT.write_text("\n".join(out), encoding="utf-8")

    print(f"Wrote {OUT.relative_to(ROOT)}: {n_taught}/{len(all_codes)} taught, "
          f"{len(all_codes) - len(unplanned)}/{len(all_codes)} planned")
    for p in problems:
        print("  check:", p)
    return 1 if unplanned else 0


if __name__ == "__main__":
    sys.exit(main())
