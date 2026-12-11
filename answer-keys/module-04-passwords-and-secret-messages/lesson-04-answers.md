# Module 4, Lesson 4 — Answers

**Lesson:** String Methods · **Expectations:** A3.1, A4.1, A4.4

Teacher-only. Do not publish or link from the site.

## Review

1. `s`, `l`, `cho`.
2. Strings can't be changed in place (`TypeError`).
3. Removes spaces (and other white space) from both ends of what the user typed.

## Teach

**Methods** (`l04_count_replace.py`)

```text
3
bonono
BANANA
2
```

**Test methods** (`l04_tests.py`): `True`, `False`, `True`, `True`, `False`.

## Predict, Then Step (`l04_char_types.py`)

1. 8 times.
2. `else` (it isn't upper, lower, or a digit).
3. `Upper: 1 Lower: 4 Digits: 2 Other: 1`.

## Investigate

**`in`** (`l04_in.py`): `True`, `True`, `False`.

**Digits** (`l04_digits_only.py`): `True`, `False`, `False`, `False`.

1. `.` and `-` aren't digits.
2. `"".isdigit()` is `False`, but some programs would then try `int("")` anyway; an empty answer needs its own check.
3. Good for a year, a PIN, or a count (never negative, never decimal). Not for any number: use `try`/`except` (Module 2).

**Username** (`l04_username.py`): `alovel`.

1. Without `.strip()`, `first[0]` is a space, so the username would start with a space.
2. Once is enough, and it covers both parts.
3. With `last = "O'Brien"`: `ao'bri`. It has an apostrophe, so it's not a good username. The Quick Build removes it.

**Spot the problem**

- Program A (`l04_mistake_unchanged.py`): `Hello, ada`. Line 2 makes `ADA` and throws it away. Fix: `name = name.upper()`. A logic error.
- Program B (`l04_mistake_attribute.py`): `Checking...`, then `AttributeError: 'str' object has no attribute 'length'` on line 3. Fix: `print(len(password))`. A run-time error.

## Modify

1. `Upper: 0 Lower: 15 Digits: 0 Other: 2`. The spaces go into `else`.
2. `elif ch == " ": spaces += 1` before `else`. Output then has `Other: 0` and `Spaces: 2`.
3. `if upper >= 1 and lower >= 1 and digits >= 1 and other >= 1: print("Strong")` / `else: print("Weak")`. `Tiger42!` is `Strong`.

## Make

See `quick-build-username-maker-marking.md`.

## Exit Ticket

```text
level 10
2
Level_10
True
```
