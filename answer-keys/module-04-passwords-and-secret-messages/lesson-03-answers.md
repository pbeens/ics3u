# Module 4, Lesson 3 — Answers

**Lesson:** Strings Up Close · **Expectations:** A3.1, A4.1, A4.4

Teacher-only. Do not publish or link from the site.

## Review

1. `ord("B")` is 66; `chr(99)` is `c`.
2. Python compares by code: `Z` is 90 and `a` is 97, so `"Zebra"` comes first.
3. `0 1 2 3`, one per line. The last number is 3, not 4.

## Teach

**Indexes** (`l03_index.py`)

```text
p
n
n
6
```

**Slices** (`l03_slice.py`)

```text
ICS
3U
2026
ICS3U
```

## Predict, Then Step (`l03_hide_password.py`)

1. `len(secret)` is 7; `len(secret) - 2` is 5.
2. `*****`.
3. `42`.
4. Output:

```text
You typed: *****42
Length: 7
```

## Investigate

**Looping by position** (`l03_loop_index.py`): `0 c`, `1 a`, `2 t`.

1. `i` is 0, 1, 2. `range(len(word))` stops before `len(word)`, which is exactly one past the last index.
2. `if i % 2 == 0:` before the `print()` (or `range(0, len(word), 2)`).

**Reverse** (`l03_reverse.py`): `desserts`, twice.

**Colour codes** (`l03_colour_split.py`): `15 118 110`.

1. `colour[0:2]`: two hex digits, because a slice stops *before* the stop index. `0:1` gives only `0`.
2. Base 16: it reads the text as hexadecimal.
3. `255 0 0`.

**Spot the problem**

- Program A (`l03_mistake_index.py`): `t`, then `IndexError: string index out of range` on line 3. `"cat"` has indexes 0, 1, 2. A run-time error.
- Program B (`l03_mistake_change.py`): `Before: cat`, then `TypeError: 'str' object does not support item assignment` on line 3. Fix: `word = "b" + word[1:]`, giving `After: bat`.

## Modify

1. `hidden = "*" * (len(secret) - 4) + secret[-4:]` gives `***er42`.
2. `hidden = secret[0] + "*" * (len(secret) - 3) + secret[-2:]` gives `t****42`.
3. `"ab"` gives `You typed: ab`: the whole password, because `len - 2` is 0 stars. Not sensible; this motivates the Make stretch.

## Make: Password Mask

Sample solution: `solutions/password_mask.py`. With `tiger42`: `Shown as: *****42`, `Length: 7`, `First and last: t 2`, `Backwards: 24regit`. With `abc` (stretch): `Shown as: ***`.

## Exit Ticket

```text
n k
etw
4
```

`s[3:]` is `work`, 4 characters.
