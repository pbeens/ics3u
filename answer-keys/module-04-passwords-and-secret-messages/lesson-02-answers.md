# Module 4, Lesson 2 — Answers

**Lesson:** Text Is Numbers Too · **Expectations:** A1.2, A3.1, A4.1, A4.4

Teacher-only. Do not publish or link from the site.

## Review

1. 13; `0xff`.
2. 256.
3. ```text
   c
   a
   t
   ```

## Teach (`l02_ord_chr.py`)

```text
65
97
B
b
```

## Predict, Then Step (`l02_message_codes.py`)

1. Three times.
2. `H` is 72 (65 + 7); `i` is 105 (97 + 8).
3. Seven bits (`1001000`): less than a byte. Every ASCII character fits in 7 bits, so it fits in one byte with room to spare.

```text
H 72 0b1001000
i 105 0b1101001
! 33 0b100001
```

## Investigate

### Capitals and small letters (`l02_case_gap.py`)

```text
32
g
Q
```

1. 32.
2. `chr(ord("m") - 32)`.
3. `100000`: one bit. Switching that single bit switches between capital and small letters.

### Comparing text (`l02_compare_text.py`)

```text
True
True
90 97
```

### Unicode and emoji (`l02_unicode_bytes.py`)

```text
A 65 1 bytes
é 233 2 bytes
€ 8364 3 bytes
😀 128512 4 bytes
```

1. Only `A` (an ASCII character) takes 1 byte; the others take 2, 3, and 4.
2. `231 20013 127918`. Bytes: `ç` 2, `中` 3, `🎮` 4.
3. Some websites and older systems only accept ASCII, count characters differently, or can't type the emoji on another device; you might be locked out.

### Spot the problem

- **Program A** (`l02_mistake_chr.py`): `H i`, then `TypeError: 'str' object cannot be interpreted as an integer` on line 2. `chr()` needs a number (a code). Fix: `chr(33)`, or `ord("!")` if the code was wanted.
- **Program B** (`l02_mistake_next_letter.py`): `After z comes {`. The code after `z` (122) is 123, which is `{`. The alphabet should wrap around to `a`. A logic error; the fix needs `%`, which comes with the Caesar cipher.

## Modify

1. For example `Sam`: `S 83`, `a 97`, `m 109`.
2. `print(ch, ord(ch), len(ch.encode("utf-8")))`.
3. A `total = 0` before the loop and `total += len(ch.encode("utf-8"))` inside it; `print("Bytes:", total)`. `Hi!😀` has 4 characters and 7 bytes.

## Make

`message_inspector.py`, for example:

```python
message = input("Message (make one up)? ")
total_bytes = 0
for ch in message:
    size = len(ch.encode("utf-8"))
    total_bytes += size
    print(f"{ch:<3}{ord(ch):>8}  {bin(ord(ch)):>22}  {size} bytes")
print("Characters:", len(message))
print("Bytes:", total_bytes)
```

With `Hi!😀`:

```text
H        72               0b1001000  1 bytes
i       105               0b1101001  1 bytes
!        33                0b100001  1 bytes
😀    128512     0b11111011000000000  4 bytes
Characters: 4
Bytes: 7
```

(An emoji often displays two columns wide, so its row may not line up exactly; that's fine.)

## Exit Ticket (`l02_exit_ticket.py`)

```text
2
A
```
