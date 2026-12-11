# Module 5, Lesson 2 — Answers

**Lesson:** Lists, Properly · **Expectations:** A1.2, A1.5, A1.6, A4.1, A4.4

Teacher-only. Do not publish or link from the site.

## Review

1. Private: it starts with `192.168.`
2. `"n"`, `"k"`, `7`.
3. `11001000`.

## Teach

**`l02_list_basics.py`**

```text
48.5 12.0
4
[48.5, 102.0, 87.25, 15.5]
```

**`l02_split_ip.py`**

```text
['192', '168', '1', '24']
4 192
192168
360
```

The line most people miss is `192168`: the parts are strings, so `+` joins them.

## Predict, Then Step (`l02_ip_binary.py`)

1. 4 times; `part` is `"192"` (a string) the first time.
2. Shows the number in binary, padded with zeros to 8 digits.
3. `00000001` and `00011000`.

```text
192  11000000
168  10101000
  1  00000001
 24  00011000
```

## Investigate

**Building a list** (`l02_append.py`)

```text
[10, 0, 42, 7]
84 4
```

1. `[10]` after the first pass; `[10, 0, 42, 7]` after the loop.
2. Each element was converted with `int()` before it was appended, so `42 * 2` is arithmetic.

**Lists change; strings don't** (`l02_lists_change.py`)

```text
['b', 'a', 't']
CAT cat
bat
```

1. Lists are *mutable* (can be changed); strings are *immutable*.
2. `.upper()` makes a new string; it doesn't change `word`.
3. `"10.0.0.5"`.

**Spot the problem**

- Program A (`l02_mistake_bounds.py`): `First: 192`, then `IndexError: list index out of range` on line 3. The bounds are 0 to 3. Fix: `parts[3]` or `parts[-1]`.
- Program B (`l02_mistake_text_sum.py`): `TypeError: unsupported operand type(s) for +: 'int' and 'str'` on line 4. `part` is a string. Fix: `total = total + int(part)` (prints `15`).
- Question 3: Program A. With three parts, `parts[4]` (and the `parts[3]` fix) is out of bounds; `parts[-1]` still works. Program B adds up however many parts there are.

## Modify

1. Depends on the student's address.
2. `print(f"{number:>3}  {number:08b}  {number:02x}")` gives `c0`, `a8`, `01`, `18`.
3. Build a string with `bits = ""` before the loop and `bits += f"{number:08b}"` inside it: `11000000101010000000000100011000`.

## Make

`ip_explainer.py`. Expected results:

- `10.0.0.5`: four lines, `00001010`, `00000000`, `00000000`, `00000101`; first `10`, last `5`.
- `192.168.1`: a message such as *That has 3 parts, not 4.*
- `192.168.1.300`: a message such as *300 is too big: each part is 0 to 255.*

Look for: `len(parts) != 4` checked before any indexing; `.isdigit()` checked before `int()`; a list built with `.append()`; first and last printed with `[0]` and `[-1]` (or `[3]`).

## Exit Ticket

```text
4 9
10
```
