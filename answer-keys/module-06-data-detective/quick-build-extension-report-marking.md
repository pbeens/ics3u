# Quick Build: Extension Report — Marking Notes

Teacher-only. Sample solution: `solutions/extension_report.py`. Default sample folder (seed 2026).

## Expected result

```text
(none)     1        62
.bin       3   2891352
.csv       8     19127
.log       6     68421
.md        1        54
.png      63   1355436
.py       16      1079
.txt      48     14310
.wav       9   2544754
.zip       2     50494
10 types, 157 files, saved to /Users/sam/ics3u/module-06/lesson-02/extension_report.csv
```

`extension_report.csv`:

```text
type,files,bytes
(none),1,62
.bin,3,2891352
.csv,8,19127
.log,6,68421
.md,1,54
.png,63,1355436
.py,16,1079
.txt,48,14310
.wav,9,2544754
.zip,2,50494
```

Check: the files column adds up to 157 and the bytes to 6945089 (the folder's total).

## What to look for

- `os.walk()` over the whole folder; the path from `os.path.expanduser("~")` and `os.path.join()`.
- Types from `os.path.splitext()`, **lower case**; `(none)` for the extensionless `.sample-folder` marker file, so `(none)` is `1` file and `62` bytes.
- Three parallel lists, no dictionaries; `kinds.index(kind)` to update.
- The CSV has exactly the heading `type,files,bytes`, is sorted by type, and is written with `newline=""`.
- Read-only: the only file written is `extension_report.csv`.

## Common problems

- Counting `.PNG` and `.png` separately (no `.lower()`). With the default folder this doesn't occur, but another seed may.
- Types printed without the dot (`png`): accept if it is consistent and `(none)` is handled.
- Not handling `(none)`: `splitext` gives `""`, which prints as a blank type.
- A report that is sorted by *first appearance*, not by type.

## Levels

| | 1–2 | 3 | 4 |
|---|---|---|---|
| Application | some types counted, or the CSV wrong | every type, bytes, CSV sorted, `(none)` handled | plus a stretch: percent column or a sort by bytes |
| Thinking | totals unchecked | counts and bytes checked against the folder's totals | comment on what the report can't say |
| Communication | no header comment | header comment, readable table | clear and consistent throughout |
