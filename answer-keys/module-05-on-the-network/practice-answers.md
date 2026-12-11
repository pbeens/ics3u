# Module 5 Practice — Answers

Teacher-only. Do not publish or link from the site. Every output was produced by running the code with Python 3.11.

## After Lesson 1

**Read and predict** (`l01_practice_read.py`)

1. `172.16.0.9` and `192.168.0.1`: they start with `172.16` (in `172.16`–`172.31`) and `192.168`.
2. Twice.
3. `2 private addresses`

**Spot the mistake** (`l01_practice_mistake.py`): `Version 4`, then `TypeError: 'bool' object is not callable` on line 5.

1. `.version` and `.is_private` are both *attributes* (values), not functions; the `()` tries to call `True` as a function.
2. `TypeError`.
3. Delete the `()`: `address.is_private` (prints `Private: True`).

**Modify**

```text
192.168.1.24 private 4
142.250.65.78 public 4
10.20.30.40 private 4
8.8.8.8 public 4
2001:db8::1 private 6
```

(Version shown with `address.version`; Python treats `2001:db8::` example addresses as private.)

**Make** (`address_report.py`): `1.1.1.1` is version 4, public. `hello` crashes with `ValueError` (fixed after Lesson 5).

## After Lesson 2

**Read and predict** (`l02_practice_read.py`)

1. `['255', '255', '255', '0']`: text.
2. 8 and 0.
3. Output:

```text
['255', '255', '255', '0']
24
```

**Spot the mistake** (`l02_practice_mistake.py`): `168`, `1`, `24`, then `IndexError: list index out of range` on line 3.

1. 1, 2, 3, 4.
2. 0 to 3; index 4 is outside them.
3. `192` (index 0). Fix: `range(len(octets))`.

**Modify**

1. `['10', '0', '0', '5']` and `4 10`.
2. `print(parts[-1])` gives `5`.
3. `numbers = []`, then `numbers.append(int(part))` in a loop: `sum(numbers)` is `15`.

**Make** (`octet_check.py`): check `len(parts) == 4` first, then `.isdigit()` and `0 <= int(part) <= 255` for each part. Test with `192.168.1.24` (good), `192.168.1` (three parts), `1.2.3.256` and `a.b.c.d` (bad parts).

## After Lesson 3

**Read and predict** (`l03_practice_read.py`)

1. `[]`, an empty list.
2. `a.ca` and `dd.ca`.
3. Output:

```text
['a.ca', 'dd.ca']
2 4
```

**Spot the mistake** (`l03_practice_mistake.py`): `0`, then `ValueError: 'cc.org' is not in list` on line 3.

1. `0`.
2. Stops with `ValueError`.
3. Fix:

```python
if "cc.org" in sites:
    print(sites.index("cc.org"))
else:
    print("not found")
```

**Modify**

1. `games.example.com is at 203.0.113.42`
2. `maps.example.com not found` (any site not in the list).
3. `1` (only `198.51.100.7`), with a counter and `.startswith("198.51.100")`.

**Make** (`lookup_three.py`): addresses vary by place and time. Look for two lists of the same length, built with `.append()`, printed with `range(len(sites))`.

## After Lesson 4

**Read and predict** (`l04_practice_read.py`)

1. Two (35 and 40).
2. `144`.
3. `144 28.8 2`

**Spot the mistake** (`l04_practice_mistake.py`): `TypeError: '>' not supported between instances of 'list' and 'float'` on line 4.

1. The whole list. It should be one element, `speeds[i]`.
2. `TypeError`.
3. `if speeds[i] > highest:` (prints `120.0`).

**Modify**

1. `Fastest: 9.5`.
2. A second variable `highest = times[0]` and `if t > highest:` gives `44.25`.
3. `round(sum(times) / len(times), 1)`: `30.0` for the original four times, `25.9` with `9.5` added.

**Make**: see `quick-build-speed-log-summary-marking.md`.

## After Lesson 5

**Read and predict** (`l05_practice_read.py`)

1. `"x"` and `"-"`.
2. `[12, 30]`.
3. Output:

```text
Skipped x
Skipped -
[12, 30] 42
```

**Spot the mistake** (`l05_practice_mistake.py`): `2.0`, then `ZeroDivisionError: division by zero` on line 4.

1. `100 / 0` raises `ZeroDivisionError`.
2. The `except` only catches `ValueError`.
3. Change line 5 to `except ZeroDivisionError:`. Output: `2.0`, `bad speed`, `4.0`.

**Modify**

1. `float("abc")` raises `ValueError`, which nothing catches: after `5.0`, `can't divide by zero`, `20.0`, the program crashes.
2. Add `except ValueError: print("not a number")`.
3. Without a check, `-4` prints `-25.0`. No: a ping can't be negative. Inside the `try`, after `float()`: `if ms < 0: print("can't be negative")`, with the division in an `else`.

**Make**: `address_report.py` with `try` around `ipaddress.ip_address()` and `except ValueError`. Tests: good `192.168.1.24`; boundary `255.255.255.255` (good) and `256.0.0.1` (bad); bad `hello`.

## After Lesson 6

**Read and predict** (`l06_practice_read.py`)

1. Three lines: `20`, `35`, `25`.
2. A string with a newline, such as `"20\n"`. `int()` ignores spaces and newlines at the ends.
3. `80`

**Spot the mistake** (`l06_practice_mistake.py`): `FileNotFoundError: [Errno 2] No such file or directory: 'note.txt'` on line 3.

1. `notes.txt`.
2. `note.txt` (no `s`).
3. `FileNotFoundError`. Fix the name on line 3 to `notes.txt` (prints `hello` and a blank line).

**Modify**

1. Each run adds the heading and both rows again (the browser keeps the file until the page reloads); after three runs there are three headings.
2. For example, `file.write("day,ms,site\n")` and `file.write("Mon,24,example.com\n")`.
3. Skip the heading, then `line.strip().split(",")[1]` for each row: `24` and `31`.

**Make** (`read_log.py`): read `network_log.csv` with `csv.reader`, skip the heading with `next()`, append `float(row[2])` for each row where it isn't `-1`, then average and highest with a loop.

## After Lesson 7

**Read and predict** (`l07_practice_read.py`)

1. 8.
2. 8.
3. Output:

```text
8.0 megabits
32.0 megabits
2.0 megabits
```

**Spot the mistake** (`l07_practice_mistake.py`): `example.ca`, then `IndexError: list index out of range` on line 5.

1. `/a/b.html`.
2. `['', 'a', 'b.html']`: three elements.
3. `parts.path.split("/")[-1]` (or `[2]`).

**Modify**

1. `http`, `games.example.com`, `/play`.
2. `print(parts.scheme == "https")`: `True` for the original, `False` for the `http` address.
3. `print(parts.path.split("/")[-1])`: `today.html` (or `play`).

**Make**: see `quick-build-web-address-splitter-marking.md`.

## After Lesson 8

**Read and predict** (`l08_practice_read.py`)

1. Yes.
2. Once (8000 is used; 8001 isn't).
3. `Free port: 8001`

**Modify**

1. `localhost 5000 /`
2. `None`. The browser uses 443, the default for `https`.
3. `if parts.port == 80 or parts.port == 443: print("safe")`, else `print("check it")`. For `8000`: `check it`.

**Make**: students add a list (`<ul>` with three `<li>` items, or plain lines) to `index.html`, restart the server in that folder, and reload `http://localhost:8000/`.

## After Lesson 9

**Read and predict** (`l09_practice_read.py`)

1. Each jump needs the hop before it (`hops[i - 1]`).
2. The time for that one hop.
3. Output:

```text
[5.0, 1.0, 21.0]
21.0
```

**Modify**

1. `['HELL', 'O WO', 'RLD']` and `3 packets`.
2. With `HELLO WORLD`: `['HEL', 'LO ', 'WOR', 'LD']` and `4 packets`.
3. `for n in range(len(packets)): print(f"{n + 1}: {packets[n]}")`.

**Make**: any data flow diagram with labelled arrows, at least four steps, and a marked spot where a packet could be lost (any link between routers).
