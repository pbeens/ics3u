# Module 5 Assignment: Is It Me or the Wi-Fi? — Marking Notes

**Expectations:** A1.6, A2.3, A3.1, A3.2, A4.5, B3.3

Teacher-only. Do not publish or link from the site.

## Part A (`m05_assignment_read.py`)

1. An index. `-1` means *no fastest site found yet*. Line 12 checks `fastest == -1` first because `times[-1]` is the *last* element: comparing with it on the first successful site would be meaningless (and `or` stops before `times[fastest]` is used).
2. Trace:

| `i` | `times[i]` | `total` | `count` | `fastest` |
|---|---|---|---|---|
| 0 | 42.0 | 42.0 | 1 | 0 |
| 1 | -1 | 42.0 | 1 | 0 (`b.com` added to `failed`) |
| 2 | 18.5 | 60.5 | 2 | 2 |
| 3 | 30.5 | 91.0 | 3 | 2 |

3. Output:

```text
Fastest: c.org 18.5
Average: 30.333333333333332
Failed: ['b.com']
```

4. `count` is the number of sites that answered. With `len(sites)`, it prints `Average: 22.75`: the failed site counts as 0 ms, which makes the connection look *faster* when a site failed.
5. Line 14 prints `Fastest: b.com -1`: `fastest` is still `-1`, and index `-1` is the last element. Then line 15 stops with `ZeroDivisionError: division by zero` (`count` is 0).
6. Any list where the first site failed, such as `[-1, 25.0, 18.5]`: `fastest` starts at the failed site, no time is less than `-1`, so it prints `Fastest: a.ca -1`. Lesson 4's trap was starting `lowest` at 0, a value that every real time beats.

## Part B checklist

| Requirement | Look for |
|---|---|
| Header | Name and date |
| DONE function | `my_name_and_address()` unchanged |
| `is_private()` | `ipaddress.ip_address(address).is_private`. `"192.168.1.24"` → `True`; `"8.8.8.8"` → `False` |
| Main program | Private or public message; a loop that appends `time_site(site)` to `times` |
| `time_site()` | `socket.create_connection((site, PORT), timeout=TIMEOUT)`, closed; milliseconds; `except socket.gaierror`, `TimeoutError`, `OSError` **in that order**, each with a message and a suggestion; returns `-1` on failure |
| `summarize()` | Own loop (no `min()`/`max()`); skips `-1` times; fastest, slowest, average over successes only; failed list; a message when every site failed, no crash |
| `log_run()` | Append mode, `newline=""`, `csv.writer`, timestamp `"%Y-%m-%d %H:%M"`, one row per site |
| Own site | A fifth site added to `SITES` |
| Docstrings | Kept on every function |

Sample solution: `solutions/network_check.py`. Check values for `summarize()`:

```text
>>> summarize(["a.ca", "b.com", "c.org", "d.net"], [42.0, -1, 18.5, 30.5])
Fastest: c.org (18.5 ms)
Slowest: a.ca (42.0 ms)
Average: 30.3 ms
Failed: ['b.com']

>>> summarize(["a.ca", "b.com"], [-1, -1])
Every site failed. It's probably your connection, not the sites.
Failed: ['a.ca', 'b.com']
```

Timing results differ on every computer and every run; mark the shape, not the numbers. `no-such-site.invalid` must always fail with the `gaierror` message (`.invalid` is reserved and never exists).

## Part C: test plan

Must include: two `is_private()` tests; a misspelled site and a `.invalid` site; two made-up `summarize()` tests (normal, and every site failing); a two-run log check; a network-off run if allowed. Expected values for timing tests should be ranges or kinds (*a number of milliseconds*, *the no-such-site message*), not exact numbers.

Notes:

- Some DNS services return an address even for a misspelled name (a "search" page), so `example.cm` might connect. A student who notices, and explains it, is showing Level 4 thinking.
- With the network off, most computers give `gaierror` for every site (no DNS); a few give `OSError`. Either is fine if there's no crash and the every-site-failed message appears.

## Part D: what I'd check next

Look for five or more checks, in order from closest to furthest, each with *what to do*, *what it tells you*, and *what next*. A sensible order:

1. Is Wi-Fi on, and connected to the right network? Is it only this device?
2. Restart the device's Wi-Fi; move closer to the router.
3. Does the device have a private address (Lesson 1)? If not (or it starts with `169.254`), the router isn't giving out addresses: restart the router.
4. Can it reach a site by IP address but not by name? Then DNS is the problem (Lesson 3).
5. Are all sites slow, or one? One slow site means that site; all slow, especially in the evening, means the connection (use the log, Lessons 4 and 6).
6. Call the provider with the log as evidence.

At least four terms explained in plain words, and a paragraph on how the log helps (a slow pattern over days, at particular times, or one site always failing).

## Common problems

- `try` around the whole loop in the main program, so one failure skips the remaining sites (Lesson 5's Program B).
- `except OSError` first, so the other messages never appear.
- `summarize()` uses `min(times)`, which picks `-1`.
- Mode `"w"` in `log_run()`, so only the last run is kept.
- Average divided by `len(sites)` (Part A question 4, in their own code).
- The timer isn't closed: `create_connection(...)` without `.close()`. Works, but leaves connections open; mention it.
