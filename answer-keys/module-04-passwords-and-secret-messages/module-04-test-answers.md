# Module 4 Test — Answers and Marking

Teacher-only. Do not publish or link from the site. Every code answer below was produced by running the code with Python 3.11.

## Part 1 (30)

**1. (3)** One mark per line.

```text
0b1101 0xc8
10 255
256 8
```

**2. (3)** One mark per line.

```text
3
M
True False
```

`C` (67) is less than `a` (97); `c` (99) isn't.

**3. (4)** One mark per line.

```text
s t
cur
secity
4
```

**4. (5)** One mark per line, and one for `6` (`find` counts from 0).

```text
hello world
2 6
Hello there
True False
```

`isalpha()` is `False` because of the space.

**5. (4)**

a) `11` and `24` (one each). `"Ab3"`: 1 capital, 1 digit. `"XY2025"`: 2 capitals, 4 digits.

b) 9 times (one mark): once per character, 3 + 6. Explanation (one mark): the `if` on line 5 is checked for every character, whatever kind it is.

**6. (3)** Two marks for the output, one for the explanation.

```text
5
0
6
```

The `total` inside `add()` is a new local variable; the global `total` is never changed.

**7. (3)** One mark per line.

```text
fqi
crr!
hi
```

`z` + 3 wraps to `c`; `!` isn't a small letter, so it's unchanged. Encoding then decoding gives the original.

**8. (3)**

a) `True`, then `False`.

b) Logic error: the function returns after looking at only the first character, so a capital later in the text is missed.

c)

```python
def has_upper(text):
    for ch in text:
        if ch.isupper():
            return True
    return False
```

**9. (2)** `1234`, then `IndexError` on line 4 (one mark). `digits` is `"1234"`, with indexes 0 to 3, so index 4 doesn't exist (one mark).

## Part 2 (16)

**10. (3)** a) 100,000 (10⁵). b) 26⁸. c) It's much longer (23 characters vs 5); each extra character multiplies the number of possibilities, so length beats a few extra kinds of character. Any answer that links length to multiplying possibilities earns the mark.

**11. (3)** a) A hash can't be turned back into the password, so a stolen list doesn't reveal passwords directly; the site checks logins by comparing hashes. b) It makes identical passwords give different hashes, so each account must be cracked separately and pre-computed lists don't work. c) The site stored the password itself (or reversibly), so a breach would reveal it; change it, and don't reuse it anywhere.

**12. (2)** One mark per row, with all five columns. For example:

| Scenario | Input | Expected | Actual | Pass or fail |
|---|---|---|---|---|
| Capital first | `"Tiger"` | `True` | `True` | Pass |
| Capital not first | `"tiGer"` | `True` | `False` | Fail |

**13. (4)** One mark each, for both parts. Sample answers:

a) Spreads by itself across a network through security holes; keep the system updated (and use a firewall).
b) Pretends to be a useful program that the user installs; download only from official stores or sites.
c) Usually arrives in an email attachment or through an unpatched system and encrypts your files for money; keep 3-2-1 backups (and updates).
d) Hides in a document (`.docm`, `.xlsm`) and runs when you enable macros; never click *Enable content* on unexpected documents.

**14. (2)** a) It runs `password_tools.py` once and lets the program use its functions as `tools.name()`; the file must be in the same folder. b) It's a module of tools: anything it prints would appear in every program that imports it.

**15. (2)** a) Any two: only 26 keys, so brute force is instant; letter frequency gives the shift away; the same letter always becomes the same letter. b) Hashing is one-way, with no key; encryption is two-way: with the key you get the message back.

## Part 3 (14)

**16. (4)** `def` with a parameter (1), loop over the characters (1), correct test such as `not ch.isalnum()` (1), counter returned, not printed (1).

```python
def count_symbols(text):
    count = 0
    for ch in text:
        if not ch.isalnum():
            count += 1
    return count
```

`count_symbols("Hi! :)")` is `4`.

**17. (4)** Short-text case (1), stars with `"*" * (len(text) - 2)` (1), last two with `text[-2:]` (1), returned (1).

```python
def mask(text):
    if len(text) <= 2:
        return "*" * len(text)
    return "*" * (len(text) - 2) + text[-2:]
```

`mask("tiger42")` is `*****42`; `mask("ab")` is `**`.

**18. (6)** Constant list (1); `has_digit()` returning `True`/`False` correctly, with `return False` after the loop (2); input and the length check (1); the common check with `.lower()` (1); `Strong enough` or one tip per problem (1).

```python
COMMON = ["password", "123456", "qwerty", "letmein"]


def has_digit(text):
    for ch in text:
        if ch.isdigit():
            return True
    return False


password = input("Make up a password: ")
problems = 0
if len(password) < 8:
    print("Tip: use at least 8 characters.")
    problems += 1
if not has_digit(password):
    print("Tip: add a digit.")
    problems += 1
if password.lower() in COMMON:
    print("Tip: that's one of the most common passwords.")
    problems += 1
if problems == 0:
    print("Strong enough")
```

Accept any correct structure, such as one `if` with `and` for *Strong enough* and separate tips in the `else`.
