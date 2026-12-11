# Module 4 Practice — Answers

**Expectations:** A1.2, A3.1, A3.2, A4.1, A4.4, B4.4, C2.2, D2.1

Teacher-only. Do not publish or link from the site.

## After Lesson 1

**Read and predict** (`l01_practice_read.py`)

```text
1 0b1 0x1
2 0b10 0x2
4 0b100 0x4
8 0b1000 0x8
16 0b10000 0x10
```

1. They're powers of two. 2. A 1 followed by more and more 0s: each power of two is one place further left. 3. Hex counts 0 to f in one digit; 16 needs a second digit, like 10 in decimal.

**Spot the mistake** (`l01_practice_mistake.py`, typing `12`)

1. A string, `"12"`. 2. `TypeError: 'str' object cannot be interpreted as an integer`: `bin()` needs a number. 3. `number = int(input("Number? "))`: the five characters `int(` and `)`. Output then: `Binary: 0b1100`.

**Modify**

1. `rgb(255, 136, 0)`: orange.
2. `green = int("00", 16)`: `rgb(255, 0, 0)`.
3. `print("Brightness:", (red + green + blue) / 3)`: `130.33333333333334` for `#ff8800` (or rounded).

**Make** (`binary_table.py`)

```python
for n in range(17):
    print(f"{n:>3}  {n:05b}  {n:>3x}")
```

## After Lesson 2

**Read and predict** (`l02_practice_read.py`)

| `ch` | `ord(ch)` | `total` |
|---|---|---|
| `C` | 67 | 67 |
| `a` | 97 | 164 |
| `b` | 98 | 262 |

1. Three times. 2. 67, 97, 98. 3. ```text
   C 67
   a 97
   b 98
   Total: 262
   ```

**Spot the mistake** (`l02_practice_mistake.py`)

1. One character; it gets three. 2. `TypeError: ord() expected a character, but string of length 3 found`. 3. `initial = "S"`: `Code: 83`.

**Modify**

1. `print(chr(ord("A") + 10))`: `K`.
2. `for n in range(26): print(chr(start + n), end=" ")`.
3. `for n in range(25, -1, -1): print(chr(start + n), end=" ")`, or `range(26)` with `chr(ord("Z") - n)`.

**Make** (`secret_codes.py`)

```python
message = input("Message (make one up)? ")
for ch in message:
    print(ord(ch), end=" ")
print()
```

## After Lesson 3

**Read and predict** (`l03_practice_read.py`)

```text
ABCD
123
3
8
```

1. Index 4 (or −4). 2. `ABCD` and `123`. 3. The space is a character too.

**Spot the mistake** (`l03_practice_mistake.py`): `a`, `m`, then `IndexError: string index out of range` on line 3. `i` is 1, 2, 3; `S` (index 0) is never printed and index 3 doesn't exist. Fix: `range(len(name))`.

**Modify**

1. `word[2:5]` (`ybo`) or `word[3:6]` (`boa`): accept either, with the reasoning.
2. `for i in range(0, len(word), 2): print(word[i])`: `k`, `y`, `o`, `r`.
3. `word[-1] + word[1:-1] + word[0]`: `deyboark`.

**Make**: `Al Li` has a first name of only 2 letters, so `[:3]` gives `Al` with no error: slices don't fail.

## After Lesson 4

**Read and predict** (`l04_practice_read.py`)

```text
sam.lee@school.ca
2
True
sam.lee at school.ca
```

**Spot the mistake** (`l04_practice_mistake.py`): `Counting...`, then `NameError: name 'a' is not defined` on line 3. Python thinks `a` is a variable. Fix: `fruit.count("a")`.

**Modify**

The starting program prints `5` and `4`.

1. `sentence.count(" ")`: `5`.
2. `sentence.replace(" ", "_").upper()`: `THE_CAT_SAT_ON_THE_MAT`.
3. `"cat" in sentence.lower()`: `True`. `"Concatenate"` also gives `True`, because `in` finds `cat` inside the word: a real problem for word filters.

## After Lesson 5

**Read and predict** (`l05_practice_read.py`): `AL`, then `GH`. `initials()` runs first and returns `gh`; then `.upper()`.

**Spot the mistake** (`l05_practice_mistake.py`): `Area: None`. The function works out 12 but never returns it. Fix: `return width * height` (or `return result`).

**Modify**

```python
def count_vowels(text):
    count = 0
    for ch in text:
        if ch.lower() in "aeiou":
            count += 1
    return count
```

`count_vowels("password")` is `2`; `count_vowels("rhythm")` is `0`. Using `ch.lower()` counts capitals without a longer string.

## After Lesson 6

**Read and predict** (`l06_practice_read.py`)

```text
0 Weak
2 OK
3 OK
5 Strong
```

1. `return "OK"` for 2; the last `return "Strong"` for 5. 2. A `return` ends the function, so the last line is reached only if neither condition was true.

**Spot the mistake** (`l06_practice_mistake.py`): `True`, then `TypeError: 'int' object is not iterable` on line 2. A `for` loop needs a string (or another sequence); 42 is a number. Test row: *a number, not text*, input `42`, expected *an error message or `False`*. Fix the call: `has_symbol(str(42))`, or check the type before calling.

**Modify**: `tigers42` scores 2 with this `score()`; 12 small letters score 2. For the `"123"` rule: `if "123" in password: points -= 1`, with a test such as `check("abc12345", 1)` (8 characters, a digit, minus 1).

## After Lesson 7

**Read and predict** (`l07_practice_read.py`)

```text
10,000 PINs
55.6 hours to try them all
```

**Spot the mistake** (`l07_practice_mistake.py`, typing `8`): `TypeError: unsupported operand type(s) for ** or pow(): 'int' and 'str'` on line 2. `length` is text. Fix: `length = int(input("Password length? "))`.

**Modify**

1. `308,915,776`.
2. `7776 ** 6`: `221,073,919,720,733,357,899,776`.
3. `94 ** 12` is `475,920,314,814,253,376,475,136`: about 2.15 times as many as six words. Close: a six-word passphrase is nearly as strong as 12 random characters, and far easier to remember.

## After Lesson 8

**Read and predict** (`l08_practice_read.py`)

```text
1 64
2 64
27 64
```

Every SHA-256 hash is 64 hex digits, whatever the input length.

**Spot the mistake** (`l08_practice_mistake.py`): `TypeError: '_hashlib.HASH' object is not subscriptable` on line 4. `digest` is a hash object, not text. Fix line 3: add `.hexdigest()`. (The browser's step-through box may word the message slightly differently.)

**Modify**

1. `413a7a80f872176e` (salted with `x7Q`).
2. `def hash_text(text): return hashlib.sha256(text.encode("utf-8")).hexdigest()`.
3. The hashes differ (`a93f3f9cb9e641d7` vs `3dc4ae43b3a06c5a`), so the login fails.

## After Lesson 9

**Read and predict** (`l09_practice_read.py`)

```text
24 24
25 25
26 0
27 1
```

**Spot the mistake** (`l09_practice_mistake.py`): `NameError: name 'encode' is not defined. Did you mean: 'decode'?` (raised inside `decode()`, called from line 5). `encode()` is defined after the call runs. Fix: move the `encode()` definition above the `print()` line.

**Modify**

1. Shift 3: `the password is tiger`.
2. `if "the" in decoded: print(shift, decoded)`.
3. `elif ch.isdigit(): result += chr((ord(ch) - ord("0") + shift) % 10 + ord("0"))`.

The starting program prints `khoor`.

**Research**: check for three accurate facts in the student's own words, a reason it matters, and a named source.

## After Lesson 10

**Read and predict** (`l10_practice_read.py`)

```text
report.pdf.exe
False
.exe
```

It looks like a PDF but is a program.

**Modify**

1. Add `".bat", ".vbs"` to the list; `run_me.BAT` gives `True` (because of `.lower()`).
2. A counter `risky_count += 1` inside `if risky:`, printed after the loop.
3. `if name.count(".") >= 2: print(name, "Check the real extension")`.
