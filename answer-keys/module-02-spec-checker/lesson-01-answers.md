# Module 2, Lesson 1 — Answers

**Lesson:** How Many Cores? · **Expectations:** A1.1, A4.3, C1.1

Teacher-only. Do not publish or link from the site.

Outputs below come from a 10-core Mac (arm64). The browser reports 1 core and `wasm32`. Students' numbers will differ; check the pattern, not the number.

## Review

1. `str`. It's text, such as `AMD64` or `arm64`: `type(platform.machine())` gives `<class 'str'>`, and it printed without quotation marks but can't be used in arithmetic.
2. `88` (joining two strings), then `16` (adding two integers).

## Predict, Then Step (`l01_core_count.py`)

```text
CPU type: arm64
Cores: 10
<class 'str'> <class 'int'>
```

1. Any guess. Most school computers have 4 to 16.
2. `<class 'str'>` (from `platform.machine()`) and `<class 'int'>` (from `os.cpu_count()`).
3. The step-through box runs Python inside the browser tab, which gives it one core. The program reports on wherever it actually runs.

## Investigate

### Calculating with cores (`l01_cores_math.py`)

```text
Cores: 10
Programs at full speed at once: 10
Each core's share of the work: 10.0%
With twice as many cores: 20
```

1. `100 / cores` gives a `float`; without `:.1f`, a computer with 6 cores would print `16.666666666666668%`. `:.1f` shows one decimal place.
2. If the work is shared equally, each core does that percentage of it.
3. Every number changes with the computer. The labels can't change.

### Who needs how many cores? (`l01_who_needs_cores.py`)

```text
This computer has 10 cores.
Email and browsing need 2: True
Gaming needs 6: True
Video editing needs 8: True
```

1. Boolean (`bool`). Each line asks "does this computer have at least this many cores?"
2. Depends on the computer. In the browser (1 core) every line is `False`.
3. Reasonable answers: email and browsing 2; gaming 6–8; video editing 8 or more. Accept any recommendation with a reason.

### Spot the problem

**Program A (`l01_mistake_join.py`)**

```text
Counting cores...
TypeError: can only concatenate str (not "int") to str
```

1. Line 5. `+` can't join a string and an integer. Fixes: `print("Cores: " + str(cores))` or `print(f"Cores: {cores}")`.

**Program B (`l01_mistake_import.py`)**

```text
CPU type: arm64
NameError: name 'os' is not defined
```

2. Python met the name `os` without being told what it is. Each module needs its own `import`; add `import os`.
3. Each printed a line before stopping: the program started running, so the errors happened at run time.

## Modify

```python
print(f"{'Cores:':<12}{os.cpu_count()}")
print(f"{'Doubled:':<12}{os.cpu_count() * 2}")
print(f"{'CPU TYPE:':<12}{cpu:>10}")
```

Accept any label wording. Students should store the core count in a variable if they use it twice.

## Make

`report_card_v2.py` has `import os`, a core-count line lined up with the other facts, and one labelled calculation. Check the calculation makes sense for the label.

## Exit Ticket

```text
Cores: 4
Half the cores: 2.0
<class 'int'>
```

Common errors: `Half the cores: 2` (`/` always gives a `float`); `<class 'str'>` for the last line.
