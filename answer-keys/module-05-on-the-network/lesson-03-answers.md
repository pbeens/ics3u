# Module 5, Lesson 3 — Answers

**Lesson:** Names to Numbers: DNS · **Expectations:** A1.6, A2.3, A3.1, A4.1, A4.4

Teacher-only. Do not publish or link from the site.

## Review

1. `['10', '0', '42', '7']`; the last index is 3.
2. `part` is a string, so `total + part` is a `TypeError`. Use `int(part)`.
3. The browser runs Python in a sealed box with a pretend network, so it makes up an answer.

## Teach

`l03_lookup.py` runs only on a real computer; the addresses change from place to place and over time.

**`l03_build_list.py`**

```text
[11, 13, 10]
wikipedia.org 13
```

## Predict, Then Step (`l03_parallel.py`)

1. From 0 to 2 (`range(3)`).
2. `203.0.113.50`.
3. Output:

```text
school.example.ca   10.20.0.15
games.example.com   203.0.113.50
news.example.org    198.51.100.7
```

## Investigate

**Linear search** (`l03_search.py`): `news.example.org is at 198.51.100.7`. The `if` runs 3 times.

1. `"not found"`, so there's something sensible to print when no site matches.
2. `maps.example.com is at not found`: it works, but the message reads badly (Modify fixes it).
3. In a long list where the match is near the start, it keeps checking every element after the match. `break` inside the `if` stops the loop once it's found.

**`in` and `.index()`** (`l03_in_index.py`)

```text
True
1
False
```

`.index("maps.example.com")` stops with `ValueError: 'maps.example.com' is not in list`.

**Spot the problem**

- Program A (`l03_mistake_append.py`): no output, then `AttributeError: 'NoneType' object has no attribute 'append'` on line 3, on the second pass. `.append()` changes the list and gives back `None`. Fix: `results.append(site)` (prints `['a.example', 'b.example']`).
- Program B (`l03_mistake_reset.py`): `['c.example']`. Line 3 empties the list every time round; move `found = []` above the loop only (delete line 3). Fixed: `['a.example', 'c.example']`.
- A is a run-time error; B is a logic error. A test with three good sites catches B, because it would expect all three.

## Modify

1. `school.example.ca is at 10.20.0.15`
2. For example, `maps.example.com is at not found`. Better: start `found = ""`, and after the loop `if found == "": print(wanted, "isn't in the list")`.
3. `1`:

```python
count = 0
for address in addresses:
    if address.startswith("10."):
        count += 1
print(count)
```

## Make

`site_lookup.py`. Look for: two lists built in step with `.append()`; a table using `range(len(sites))` and padding such as `:<20`; a search written as a loop (not `in` or `.index()`) with a *not in my list* message. A misspelled site crashing is expected at this point.

## Exit Ticket

```text
['DNS', 'IP', 'TCP'] 3
1
```
