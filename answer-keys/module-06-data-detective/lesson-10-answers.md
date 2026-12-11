# Module 6, Lesson 10 — Answers

**Lesson:** Testing with Every Case · **Expectations:** A1.5, A4.1, A4.4, A4.5

Teacher-only. Do not publish or link from the site. Every output was produced by running the code with Python 3.11, on a sample folder built with the default seed (2026). A folder listing's **order** depends on the operating system; don't mark order.

## Review

1. `return` hands a value back and ends the function; no `return` gives `None`.
2. It goes at index 1: `[90, 60, 50, 20]`, and `20` falls off the end.
3. `IndexError`, on the fourth time round, after three correct lines.

## Teach

Kinds of test: ordinary, edge (empty, one file, a tie, a zero-byte file), bad input (a missing folder, a file instead of a folder), scale. The expected result is written *before* running. A failed test means the program or the test is wrong; tracing decides.

## Predict, Then Step

**`l10_empty_list.py`**

```text
```

Then it stops with `IndexError: list index out of range` on line 15.

1. It returns `0` (the loop doesn't run). 2. `names[0]` fails: `IndexError` on line 15.

**`l10_guard.py`**

```text
Biggest: b.txt
No files to compare
```

## Investigate

**Ties** (`l10_ties.py`)

```text
['c.png', 'a.png', 'b.png']
[900, 500, 500]
```

1. `['c.png', 'a.png', 'b.png']`. 2. `a.png` and `b.png` stay; `d.png` falls off. `>=` decides (a new file goes *after* equal ones). 3. Either rule is fine if the plan states it.

**Self-checking tests** (`l10_test_table.py`)

```text
PASS empty folder
PASS one file
PASS zero-byte file
PASS three files
```

1. PASS or FAIL with the label. 2. The empty folder: `total_size([])` must be `0`, because the loop never runs.

*Wrong expected value* (`l10_mistake_expected.py`)

```text
FAIL two small files - expected 3000 but got 4000
PASS big and small
```

1. The first test fails. 2. 1500 + 2500 = 4000: the program is right and the test is wrong. 3. A wrong test is worse in some ways: it can make a right program look broken, or a broken one look right.

**Other folders** (`l10_try_folders.py`)

```text
sample-folder: 157 files, 6945089 bytes
empty-folder: no files
photos-backup.zip: not a folder, so there is nothing to scan
no-such-folder: not a folder, so there is nothing to scan
```

The sample folder is real with files; `empty-folder` is empty; `photos-backup.zip` and `no-such-folder` aren't folders. The `os.path.isdir(folder)` test stops the crash.

## Modify

```python
def total_size(sizes):
    """
    Return the total of a list of sizes.
    """
    total = 0
    for size in sizes:
        total += size
    return total


def check(label, actual, expected):
    """
    Print PASS or FAIL for one test.
    """
    if actual == expected:
        print("PASS", label)
    else:
        print("FAIL", label, "- expected", expected, "but got", actual)


check("empty folder", total_size([]), 0)
check("one file", total_size([500]), 500)
check("three files", total_size([100, 200, 300]), 600)
check("all zero bytes", total_size([0, 0, 0]), 0)
check("deliberate failure", total_size([1, 2]), 4)
```

```text
PASS empty folder
PASS one file
PASS three files
PASS all zero bytes
FAIL deliberate failure - expected 4 but got 3
```

A negative size can't happen; whether to check for it is a design decision (reject it, or trust the operating system).

## Make

Marking: at least eight tests; expected results written first; includes an empty folder, one file, a tie, a missing folder, a file instead of a folder, and `sample-folder-7`; one sentence on what to change for every FAIL. `sample-folder-7` (seed 7) results are in `assignment-marking.md`.

## Exit ticket

```text
0
False
```

`0` then `False`. (`>` doesn't replace on a tie; the list isn't empty.)

## Practice programs

See `practice-answers.md`.
