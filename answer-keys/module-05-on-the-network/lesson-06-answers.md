# Module 5, Lesson 6 — Answers

**Lesson:** Keep a Log · **Expectations:** A1.6, A3.1, A4.1, A4.4

Teacher-only. Do not publish or link from the site.

## Review

1. Python runs the first `except` that matches, and `OSError` matches almost every network problem (`TimeoutError` is a kind of `OSError`). Put first, it would catch the timeout too, and the timeout message would never show.
2. For example: normal `75`; boundaries `0` and `100` (allowed) or `-1` and `101` (just outside); bad `abc` or `""`.
3. Milliseconds (thousandths of a second).

## Teach

**`l06_write_read.py`**

```text
first run
second run

2 lines
```

The blank line comes from `print()` adding its own newline after the text's last `\n`.

**`l06_append.py`**: 3 lines.

```text
['Monday', '31.5']
['Tuesday', '18.0']
['Wednesday', '44.25']
```

## Predict, Then Step (`l06_csv_log.py`)

1. 3 rows, counting the heading.
2. Commas.
3. Output (followed by a blank line):

```text
time,site,ms
2026-12-14 09:05,example.com,31.5
2026-12-14 09:05,python.org,18.0
```

## Investigate

**Reading a CSV back** (`l06_read_csv.py`): `[48.5, 102.0, 87.25] 102.0`.

1. Reads (and skips) the heading row. Without it, `float("mbps")` raises `ValueError`.
2. A string: everything read from a file is text. `float()` turns it into a number.
3. Lessons 2 and 3 (and every list built in this module).

**Timestamps**

1. So sorting the text sorts the times in order (and every timestamp is the same length).
2. The day of the week, such as `Monday`.
3. Networks are busier in the evening, so a slow connection at 8 p.m. but not 8 a.m. points to busy shared lines rather than this computer.

**Spot the problem**

- Program A (`l06_mistake_overwrite.py`): `Wed` (and a blank line). Each pass opens the file with `"w"`, which empties it. Fix: use `"a"` (but then the file keeps growing every run), or move the `with` line above the `for` so the file is opened once (prints `Mon`, `Tue`, `Wed`).
- Program B (`l06_mistake_number.py`): `TypeError: write() argument must be str, not float` on line 3. `write()` needs a string. Fix: `file.write(str(48.5))` or `file.write(f"{48.5}")`.
- Question 3: yes. The file holds `Speed: ` with nothing after it.

## Modify

1. `with open("log.txt", "a") as file: file.write("Thursday 22.5\n")` (any day and number).
2. `float(line.split()[1])` for each line: with the Thursday line above, `31.5`, `18.0`, `22.5`, total `72.0`.
3. The lines are added again each run, so the list grows (Monday and Tuesday appear twice after two runs). The browser keeps its in-memory files until the page is reloaded.

## Make

`log_run.py`. The heading check:

```python
import os

new_file = not os.path.exists("network_log.csv")
with open("network_log.csv", "a", newline="") as file:
    writer = csv.writer(file)
    if new_file:
        writer.writerow(["time", "site", "ms"])
```

The check must happen *before* `open()`, because opening in `"a"` mode creates the file. After three runs, the spreadsheet shows one heading row and three rows per site (three timestamps).

## Exit Ticket

```text
['c']
```

The last `"w"` empties the file before writing `c`.
