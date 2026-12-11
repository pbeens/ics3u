# Module 5, Lesson 5 — Answers

**Lesson:** When the Network Fails · **Expectations:** A3.2, A4.1, A4.5, B3.3

Teacher-only. Do not publish or link from the site.

## Review

1. So the starting value is a real element of the list; starting at 0 would never be beaten by a positive time.
2. `Not a number`.
3. Stops with `ZeroDivisionError` (`sum([])` is 0, and `len([])` is 0).

## Teach

`l05_safe_timer.py` runs only on a real computer. On a network that blocks `10.255.255.1` quickly instead of ignoring it, the third line may be the `OSError` message instead of the timeout.

**`l05_average_safe.py`**

```text
25.0
0
```

## Predict, Then Step (`l05_which_except.py`)

1. No: `100 / 25` prints `4.0`.
2. `int("abc")` on line 3 raises `ValueError`; the first `except` catches it.
3. The `ZeroDivisionError` block.

```text
4.0
abc isn't a number
can't divide by zero
```

**`l05_sqrt_negative.py`**

```text
16 4.0
-4 has no real square root
```

## Investigate

**A full range of test cases** (`l05_test_cases.py`)

```text
'25.5' 25.5
'0' 0.0
'-3' -1
'fast' -1
'' -1
```

1. Normal: `"25.5"`. Boundaries: `"0"` (allowed) and `"-3"` (just outside). Bad: `"fast"` and `""`.
2. As given in the plan.
3. Any sensible extra: `"1e3"` gives `1000.0` (perhaps surprising), `" 12 "` gives `12.0` (`float()` ignores spaces at the ends), `"0.0"` gives `0.0`.

**Spot the problem**

- Program A (`l05_mistake_wrong_except.py`): `ZeroDivisionError: division by zero` on line 3. The `except` catches the wrong kind of exception. Fix line 4: `except ZeroDivisionError:` (prints `No times yet.`).
- Program B (`l05_mistake_too_much.py`): `Skipped a bad value`, `Total: 20`. The `try` is around the whole loop, so `"oops"` ends the loop and `"30"` is never reached. Put the `try` *inside* the loop, around `total += int(text)`: then `Total: 50`.
- A bad value in the middle of the list.

**Plan your tests**: for example:

| Scenario | Input | Expected |
|---|---|---|
| Normal | `python.org` | an address |
| Misspelled | `pyhton.org` | a *no such site, check the spelling* message (some DNS servers return an address for misspellings) |
| Doesn't exist | `no-such-site.invalid` | the *no such site* message |
| Network off | `python.org` | the *no such site* or *couldn't connect* message, never a crash |

## Modify

1. `'0.0' 0.0` and `' 12 ' 12.0`.
2. Add `if ms > 10000: return -1` (or `ms < 0 or ms > 10000`): `'10000' 10000.0`, `'10000.5' -1`.
3. `if parse_ms(test) == -1: print(repr(test), "rejected")`, otherwise `OK`.

## Make

`safe_lookup.py`. Look for:

```python
def look_up(site):
    """
    Return the IP address of site, or "failed" if it can't be found.
    """
    try:
        return socket.gethostbyname(site)
    except socket.gaierror:
        print(f"Couldn't find {site}. Check the spelling.")
    except OSError:
        print(f"Couldn't look up {site}. Are you online?")
    return "failed"
```

and a failure count compared with `len(sites) / 2`. With the network off, every lookup fails, so the program prints *Most lookups failed: check your connection*.

## Exit Ticket

```text
5
zero
done
```
