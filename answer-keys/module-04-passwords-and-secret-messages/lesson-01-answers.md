# Module 4, Lesson 1 — Answers

**Lesson:** Everything Is a Number · **Expectations:** A1.2, A3.1, A4.1, A4.4

Teacher-only. Do not publish or link from the site.

## Review

1. 1024.
2. ```text
   2
   4
   8
   16
   ```
3. `42`. `int("forty-two")` is a `ValueError`: `int()` only reads digits.

## Teach

### Counting in binary (`l01_count_in_binary.py`)

```text
0 0000
1 0001
2 0010
3 0011
4 0100
5 0101
6 0110
7 0111
8 1000
```

Four switches make 16 patterns (0 to 15).

### Python's binary tools (`l01_binary_tools.py`)

```text
0b101
0b1101
13
11
```

## Predict, Then Step (`l01_powers_of_two.py`)

1. Ten lines.
2. `10 bits: 1024 values`.
3. 256 (8 bits: `2 ** 8`), the values 0 to 255.

```text
1 bits: 2 values
2 bits: 4 values
3 bits: 8 values
4 bits: 16 values
5 bits: 32 values
6 bits: 64 values
7 bits: 128 values
8 bits: 256 values
9 bits: 512 values
10 bits: 1024 values
```

## Investigate

### Hex (`l01_hex_tools.py`)

```text
0xff
0x10
255
0a ab
```

### This website's colour (`l01_colour.py`)

```text
rgb(15, 118, 110)
Back to hex: #0f766e
```

1. Green (118), then blue (110), with very little red: a blue-green, which is teal.
2. 255: each colour is one byte.
3. `#ffffff` is rgb(255, 255, 255), white; `#000000` is rgb(0, 0, 0), black.

### Your network card's address (`l01_mac_address.py`)

The values depend on the computer. A made-up example of the format:

```text
As a number: 2834224489202
In hex:      0293e4f1a2f2
In binary:   000000101001001111100100111100011010001011110010
Bits needed: 42
```

1. Hex: 12 characters instead of 48, and each pair is one byte.
2. In the browser, the address is random and changes when the page reloads. On the classroom computer, it's the same every time: it's the real hardware address.
3. The operating system shows the same 12 hex digits, usually split into pairs with `:` or `-` (for example `02:93:e4:f1:a2:f2`). If it doesn't match, the computer is probably using a private (random) Wi-Fi address, or Python read a different network card (Ethernet instead of Wi-Fi).

"Bits needed" is 48 or fewer: leading zeros don't count.

## Spot the Problem

- **Program A** (`l01_mistake_base.py`): `13`, then `ValueError: invalid literal for int() with base 2: '102'` on line 2. Binary has only the digits 0 and 1. A run-time error.
- **Program B** (`l01_mistake_compare.py`): `Not a match: 0b1000`. `bin()` puts `0b` in front, so `"0b1000"` isn't equal to `"1000"`. Fix: `if code == "0b1000":`, or `code = f"{8:b}"`. A logic error.
- Program B is the logic error.

## Modify

1. `Decimal: 200`, `Binary:  0b11001000`, `Hex:     0xc8`.
2. `print("Hex:    ", f"{number:x}")` gives `c8` (or `2a` for 42).
3. `print("Check:", int(bin(number), 2) == number)` gives `True`. (`int()` accepts the `0b` in front when the base is 2.)

## Make

`number_converter.py`, for example:

```python
try:
    number = int(input("Whole number? "))
    binary = bin(number)
    hexa = hex(number)
    print(f"Decimal: {number:>10}")
    print(f"Binary:  {binary:>10}")
    print(f"Hex:     {hexa:>10}")
    if int(binary, 2) == number and int(hexa, 16) == number:
        print("Check: OK")
    else:
        print("Check: something went wrong")
except ValueError:
    print("Please type a whole number, like 42.")
```

With 42:

```text
Whole number? 42
Decimal:         42
Binary:    0b101010
Hex:           0x2a
Check: OK
```

## Exit Ticket (`l01_exit_ticket.py`)

```text
6
0x10
0b100
```
