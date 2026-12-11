# Module 4, Lesson 6 — Answers

**Lesson:** Password Strength Checker · **Expectations:** A3.2, A4.4, B2.3, B4.4

Teacher-only. Do not publish or link from the site.

## Review

1. You can only say "no digits" after checking every character.
2. Nothing: the function makes its own local `count`.
3. Call the benchmark functions (`benchmark.time_it()` and so on) from another program, without copying them.

## Teach (`l06_strength.py`)

```text
LetMeIn 0
tiger 0
Tiger42! 4
purple ocean lamp 3
```

- `LetMeIn`: common (ignoring capitals), so 0.
- `tiger`: under 8, no digit, capital, or symbol: 0.
- `Tiger42!`: 8 or more, digit, capital, symbol: 4.
- `purple ocean lamp`: 8 or more, 12 or more, symbol (the spaces): 3.

## Predict, Then Step (`l06_test_plan.py`)

```text
Password             Expected Actual
qwerty                      0      0  PASS
tiger                       0      0  PASS
tigers42                    2      2  PASS
Tiger42!                    4      4  PASS
Tiger42!Tiger               5      5  PASS
```

3. So the program can compare and print PASS or FAIL. Printing a score alone doesn't say whether it's right.

## Investigate

**Module**

1. Nothing is printed; it only defines functions and a list.
2. Runs `l06_password_tools.py` once and lets the program use its functions as `tools.name()`.
3. In the same folder.

`Tiger42!` gives `Score: 4 out of 5` and the length tip (it has a digit).

**Spot the problem** (`l06_mistake_common.py`): `True`, `False`. `in` compares exactly, and `L` isn't `l`. Fix: `return password.lower() in COMMON`. Test row: *Common password with capitals*, `LetMeIn`, expected `True` (or score 0).

**Is the scoring fair?** `Password1!` scores 4 but is in every attacker's list; `purple ocean lamp` scores 3 but is long; `aaaaaaaaaaaa` scores 2 but is trivially guessed. Good rule changes: more weight on length, check against a longer common list, take points off for repeated characters or keyboard patterns.

## Modify

1. `check("abcdefghijkl", 2)`: PASS.
2. Any wrong expected value prints `FAIL`.
3. With a small-letter point: `qwerty` 0 (still common), `tiger` 1, `tigers42` 3, `Tiger42!` 5, `Tiger42!Tiger` 6. Four of the five tests change.

## Make

`password_tools.py` matches `l06_password_tools.py` (students may add `has_lower()`). Check that it prints nothing when run, has docstrings, and that `check_password.py` imports it. Test plan: at least six rows with the expected column worked out first; look for boundaries (7, 8, 11, 12 characters) and a common password with capitals.

## Exit Ticket

`0 2`
