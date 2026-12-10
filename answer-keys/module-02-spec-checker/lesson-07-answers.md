# Module 2, Lesson 7 — Answers

**Lesson:** When Users Type Nonsense · **Expectations:** A4.1, A4.3, B2.5, B3.3

Teacher-only. Do not publish or link from the site.

## Review

1. `int("4.7")`: `ValueError: invalid literal for int() with base 10: '4.7'`. `float("lots")`: `ValueError: could not convert string to float: 'lots'`.
2. A `ZeroDivisionError` (`integer division or modulo by zero` in Python 3.11; the wording varies by version).
3. When none of the conditions above it is `True`.

## Teach

**`l07_crash.py`** (typing `lots`): `ValueError: could not convert string to float: 'lots'` on line 1. Nothing else prints.

**`l07_try.py`** (typing `lots`):

```text
Size in GB? lots
Please type a number, like 4.7
Done
```

## Predict, Then Step (`l07_both.py`, typing `120` and `0`)

```text
Free space in GB? 120
Movie size in GB? 0
A movie can't be 0 GB. Try again with its real size.
Thanks for using the movie counter.
```

1. Line 4: `120.0 // 0.0` raises `ZeroDivisionError`.
2. Lines 1–4 run, line 5 is skipped, lines 6–7 are skipped, lines 8–9 run, and line 10 runs.
3. `Numbers only, please, like 120 or 4.7.` and then `Thanks for using the movie counter.`

## Investigate

### Zero (`l07_zero.py`, typing `0`)

```text
Movie size in GB? 0
A movie can't be 0 GB.
```

1. Line 4. Dividing by zero has no answer, so Python raises an error rather than guessing.
2. No: the `try` block stops at line 4.

### When the except is wrong (`l07_mistake_wrong_except.py`, typing `lots`)

`ValueError: could not convert string to float: 'lots'` on line 2. Nothing prints.

1. The `except` only catches `ZeroDivisionError`. A `ValueError` isn't caught, so the program crashes as if there were no `try`.
2. Add:

```python
except ValueError:
    print("Please type a number, like 4.7")
```

### Values that convert but make no sense (`l07_negative.py`, typing `-4`)

```text
Movie size in GB? -4
A movie's size must be more than 0 GB.
```

1. `float("-4")` works, so there's no error to catch. The value is legal Python but impossible in real life, so `if` checks it.
2. Negative movie counts, or more space "freed" by adding movies: nonsense answers with no error.

### Friendly messages

Accept any message that says what went wrong and what to do, without blaming. For example:

| Unfriendly | Better |
|---|---|
| `ERROR` | `That didn't work. Please type the size as a number, like 4.7.` |
| `Invalid input` | `Please type a number of gigabytes, like 4.7.` |
| `ValueError: could not convert string to float: 'lots'` | `"lots" isn't a number. Please type the size in GB, like 4.7.` |
| `You entered a bad number, idiot` | `Sizes must be more than 0 GB. Please try again.` |

## Modify

1. `"lots"`: `Bad input` (or the student's friendlier version). `"0"`: `A movie's size must be more than 0 GB.` `"-4"`: the same.
2. ```python
   elif movie_gb > free_gb:
       print("That movie won't fit at all.")
   ```
   placed after the `<= 0` check and before `else`.
3. Any friendly message.

## Make

A copy of `movies_on_my_drive.py` that survives `lots`, an empty answer, `0`, and `-4`, each with a friendly message. `try`/`except ValueError` handles words and blanks; an `if` (or `except ZeroDivisionError`) handles 0; an `if` handles negatives. The partner's crash list should be empty.

## Exit Ticket

```text
Not a whole number
Finished
```

`Cores:` never prints: the error on line 2 stops the `try` block immediately.
