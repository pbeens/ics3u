# Module 4, Lesson 5 — Answers

**Lesson:** Writing Functions · **Expectations:** A3.2, A4.1, A4.4

Teacher-only. Do not publish or link from the site.

## Review

1. `1` (one small `i`); `True`.
2. Sends a value back to where the function was called, and ends the function.
3. `None`.

## Teach

**`has_digit`** (`l05_has_digit.py`): `False`, `True`. For `"tiger42"` the loop stops at `4`, the sixth character, and never looks at `2`.

**`count_upper`** (`l05_count_upper.py`): `2`, `1`.

## Predict, Then Step (`l05_calls.py`)

1. `"Tiger".lower()` is `"tiger"`, which is different from `"Tiger"`, so there's at least one capital.
2. `mixed_case`, then `has_upper`, then (because `and` needs both) `has_lower`.
3. `False`, `True`. For `"tiger"`, `has_upper()` is `False`, so `and` doesn't need to call `has_lower()` at all; the stepper shows this.

## Investigate

**Local and global** (`l05_scope.py`)

```text
False True
1
0
```

1. Global: `MIN_LENGTH`, `count`. Local: `text` (in `long_enough`), `count` inside `add_one`.
2. It's global: functions can read globals.
3. `count = 1` inside the function makes a new local `count`.

**Spot the problem**

- Program A (`l05_mistake_early.py`): `True`, `False`. It returns after looking at only the first character. Fix: delete `else:` and its `return False`, and put `return False` after the loop. A logic error; a test plan catches it if it tests a digit that isn't first.
- Program B (`l05_mistake_scope.py`): no output, then `NameError: name 'tag' is not defined` on line 7. Fix: `tag = make_tag("Python")`, then `print(tag)`. A run-time error; Python catches it.

**Plan**: steps such as strip spaces at the ends, make it lowercase, turn spaces into hyphens, drop anything that isn't a letter, digit, hyphen, or dot. The one-character decision is `keep_char(ch)`.

## Modify

```python
def has_symbol(text):
    for ch in text:
        if not ch.isalnum():
            return True
    return False


def count_digits(text):
    count = 0
    for ch in text:
        if ch.isdigit():
            count += 1
    return count
```

`has_symbol("Tiger42")` is `False`; `has_symbol("Tiger42!")` is `True`; `count_digits("2026 is 10 away")` is `6`.

## Make

See `quick-build-file-name-cleaner-marking.md`.

## Exit Ticket

```text
7
9
```

`f(1, 0)` is 2, then `f(2, 5)` is 9.
