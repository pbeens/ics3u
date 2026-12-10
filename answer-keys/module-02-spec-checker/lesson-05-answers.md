# Module 2, Lesson 5 — Answers

**Lesson:** Making Decisions · **Expectations:** A1.1, A1.4, A2.2, A4.1

Teacher-only. Do not publish or link from the site.

## Review

1. `"77"` (the string repeated), then `14`.
2. `False`.
3. It checked the operating system's name and printed a different message depending on it: the program chose which line to run.

## Teach (`l05_compare.py`)

```text
False
True
False
True
True False
```

## Predict, Then Step (`l05_room.py`)

Typing `50`, then `70`:

```text
Free space in GB? 50
Download size in GB? 70
Not enough space.
Free up 20.0 GB first.
Check complete.
```

1. `False` (70 is not less than or equal to 50). Lines 7, 8, and 9 run.
2. As above.
3. Line 9: it isn't indented, so it's not part of the `if` or `else`.

Typing `120`, then `70`:

```text
Free space in GB? 120
Download size in GB? 70
There's room. Go ahead.
You'll have 50.0 GB left.
Check complete.
```

## Investigate

### A decision about this computer (`l05_room_this_computer.py`)

Browser:

```text
Free: 2.0 GB
Room for the download: False
Free up some space first.
```

Classroom Mac (34.8 GB free): the same, with `Free: 34.8 GB`.

1. `bool`. `False` in the browser.
2. `has_room` already holds `True` or `False`, which is what `if` needs. `if has_room:` means "if `has_room` is `True`".
3. Depends on the computer.

### Spot the problem

**Program A (`l05_mistake_equals.py`)**: `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?` on line 2. Nothing runs, not even the `input()`.

1. Python checks the whole file for syntax errors before running any of it. Fix: `if free_gb == 0:`.

**Program B (`l05_mistake_indent.py`)**:

```text
There's room.
Delete some files first.
```

2. A logic error. Line 7 isn't indented, so it runs every time. Fix: indent it under `else:`.
3. A syntax error breaks Python's rules, so it's found when the file is read. Program B follows the rules; it just doesn't do what the programmer meant, so only testing finds it.

### Plan the Quick Build

"If the power draw is 0 or less, print a message asking for a power draw above 0, and don't calculate. Otherwise, work out and print the hours."

## Modify

1. The `else` branch: `Not enough space.`, `Free up 20.0 GB first.`, `Check complete.`
2. Only when `download_gb` equals `free_gb` (100): `<=` says there's room, `<` says there isn't.
3. `print(f"It uses {download_gb / free_gb * 100:.0f}% of your free space.")`: `It uses 70% of your free space.`

## Make

See `quick-build-battery-life-estimator-marking.md`.

## Exit Ticket

```text
True
Plug in soon
Done
```

Common errors: leaving out `True` (line 2 prints the comparison itself); leaving out `Done`.
