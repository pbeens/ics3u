# Module 6 Practice — Answers

Teacher-only. Do not publish or link from the site. Every output was produced by running the code with Python 3.11.

## After Lesson 1

**Read and predict** (`l01_practice_read.py`)

1. 1000 bytes.
2. `lab-power-readings.csv` (7895) and `screen-time-sam.csv` (2050). `screen-time-alex.csv` (692) doesn't.
3. `big` is `['lab-power-readings.csv', 'screen-time-sam.csv']`. Output:

```text
2 files over 1 KB:
['lab-power-readings.csv', 'screen-time-sam.csv']
```

**Spot the mistake** (`l01_practice_mistake.py`): `track-01.wav 348 KB` and `track-02.wav 282 KB`, then `IndexError: list index out of range` on line 5.

1. `names` has 3 items; `sizes` has 2.
2. `IndexError` on line 5, when `i` is `2` (`sizes[2]` doesn't exist).
3. `sizes = [348706, 282854, 125814]` prints a third line, `track-03.wav 125 KB`. In an `os.scandir()` loop, each entry's name and size are appended together, in the same pass, so the two lists always have the same length.
