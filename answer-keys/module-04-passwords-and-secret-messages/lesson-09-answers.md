# Module 4, Lesson 9 — Answers

**Lesson:** Why Simple Ciphers Fail · **Expectations:** A1.2, A4.1, A4.4, B1.1, D2.1

Teacher-only. Do not publish or link from the site.

## Review

1. 97 and 122; `{`.
2. No: hashing is one-way.
3. `2`; whether a number is even or odd.

Board message `phhw dw qrrq` is `meet at noon` (shift 3).

## Teach

**One letter** (`l09_shift_letter.py`)

```text
25 2
c
```

**Whole message** (`l09_caesar.py`)

```text
phhw dw qrrq
meet at noon
```

## Predict, Then Step (`l09_brute_force.py`)

1. 26 lines.
2. Shift 3: `cat`.
3. A computer: well under a millisecond. A person: a few minutes.

Output (shift, then result): `0 fdw`, `1 ecv`, `2 dbu`, `3 cat`, `4 bzs`, … `25 gex`.

## Investigate

**Frequency** (`l09_frequency.py`)

```text
Most common: h 15
Guess: shift 3
```

1. `h`; `h` is 3 after `e`, so the shift is 3. (The message is *the secret meeting is at the tree near the river before the sun sets*.)
2. If the most common letter comes before `e` in the alphabet, the difference is negative; `% 26` turns it into a shift from 0 to 25.
3. Short messages, or ones with few `e`s.

**Spot the problem**

- Program A (`l09_mistake_wrap.py`): `def`, then `{|}`. No wraparound. Fix: the three steps with `% 26`.
- Program B (`l09_mistake_case.py`): `kl`, then `el`. `ord("H") - ord("a")` is −25; plus 3 is −22, and −22 % 26 is 4, which is `e`. Fix: an `elif ch.isupper():` branch using `ord("A")`.

## Modify

1. Varies; the neighbour breaks it with brute force.
2. Both give the original message: 26 and 52 are whole trips round the alphabet.
3. Shift 8. No safer: two shifts are just one bigger shift.

## Make: Caesar Cipher

Sample solution: `solutions/caesar.py`. `Meet at Noon!` with shift 3 gives `Phhw dw Qrrq!`, and decoding gives it back.

## Exit Ticket

```text
2
c
```
