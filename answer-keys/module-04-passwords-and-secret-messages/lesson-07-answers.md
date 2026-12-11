# Module 4, Lesson 7 — Answers

**Lesson:** How Long to Crack? · **Expectations:** A3.1, A4.1, A4.4, B1.1

Teacher-only. Do not publish or link from the site.

## Review

1. 4: 8 or more characters, digit, capital, symbol.
2. Scenario, input, expected result, actual result, pass or fail.
3. 256, which is 2⁸.

## Teach

**PINs** (`l07_pins.py`)

```text
4 digits: 10,000 possible PINs
6 digits: 1,000,000 possible PINs
8 digits: 100,000,000 possible PINs
```

**Character sets** (`l07_charsets.py`, length 8)

```text
Digits only:                 100,000,000
Lowercase:               208,827,064,576
Upper and lower:      53,459,728,531,456
Letters, digits:     218,340,105,584,896
Every key:         6,095,689,385,410,816
```

## Predict, Then Step (`l07_length_wins.py`)

```text
6,095,689,385,410,816
43,608,742,899,428,874,059,776
Longer wins: True
7,154,030 times as many
```

1. The second is longer (16 vs 8); the first uses more kinds (94 vs 26).
3. How many times more possibilities the long password has.

## Investigate

**Guess speed**: `Found 7351 after 7352 guesses` (the count starts at 0000). Speed varies: millions per second on a classroom computer (about 7.8 million locally when written), fewer in the browser.

**Crack time** (`l07_crack_time.py`)

```text
6 characters: 5.7 seconds
8 characters: 6.1 hours
10 characters: 3 years
12 characters: 10,230 years
```

1. That every possibility is tried; on average the attacker finds it halfway.
2. So each number gets the smallest unit that fits; checking years first would label everything in years.
3. 3,844 times (62 × 62): two more characters, each with 62 choices.

**Spot the problem**

- Program A (`l07_mistake_power.py`): `Combinations: 496`. `*` should be `**`. A logic error; an extreme-case estimate (even 2 characters have 3,844) shows it's far too small.
- Program B (`l07_mistake_join.py`): `Cracked in about...`, then `TypeError: can only concatenate str (not "float") to str` on line 3. Fixes: `"Time: " + str(years) + " years"` or `f"Time: {years} years"`.

## Modify (passphrase)

1. `range(5)` and `len(WORDS) ** 5`: 1,048,576.
2. 20 words, 4 at a time: 160,000.
3. `secrets` uses the operating system's secure randomness; `random` follows a formula that can be predicted.

## Make: Crack Table

Sample solution: `solutions/crack_table.py`.

```text
Length  Digits            Small letters         Every key
4       0.0 seconds       0.0 seconds           0.0 seconds
6       0.0 seconds       0.0 seconds           1.1 minutes
8       0.0 seconds       20.9 seconds          7.1 days
10      1.0 seconds       3.9 hours             171 years
12      1.7 minutes       110.5 days            1,509,133 years
14      2.8 hours         205 years             13,334,702,885 years
16      11.6 days         138,282 years         117,825,434,688,642 years
```

The shortest small-letter length over 100 years is 14 (13 is about 8 years). So a passphrase of three or four everyday words, all small letters, is already beyond brute force.

## Exit Ticket

```text
8 100
7
```
