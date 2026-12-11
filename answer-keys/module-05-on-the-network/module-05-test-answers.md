# Module 5 Test — Answers and Marking

Teacher-only. Do not publish or link from the site. Every code answer below was produced by running the code with Python 3.11.

## Part 1 (30)

**1. (3)** One mark per line.

```text
True False
4 6
True
```

`172.40` is outside `172.16`–`172.31`, so it's public. `fe80::1` is IPv6.

**2. (4)** One mark per line.

```text
['10', '0', '42', '7']
4 42
07
49
```

Line 3 joins two strings.

**3. (4)** One mark for each of the first two lines; two for the last (one for the list, one for the sum).

```text
[25.0, 35.5, 12.0]
3 71.0
[3, 4, 2] 9
```

**4. (5)**

a) **(3)** One mark for `best`, one for `slow`, one for a complete, correct table.

| `i` | `times[i]` | `best` | `slow` |
|---|---|---|---|
| 0 | 30.5 | 0 | 1 |
| 1 | 12.0 | 1 | 1 |
| 2 | 41.0 | 1 | 2 |
| 3 | 12.0 | 1 | 2 |

b) **(1)** `b.com 12.0 2`

c) **(1)** Line 6 uses `<`: when `d.net`'s `12.0` comes along, it isn't *less than* `12.0`, so `best` stays at the first one found.

**5. (4)** One mark per line.

```text
2.0
not a number: zero
can't divide by zero
-8.0
```

**6. (3)**

a) **(2)**

```text
75
2
```

b) **(1)** `45`: `"w"` empties the file first, so only `Tue,45` is left.

**7. (3)** One mark per line.

```text
https shop.example.ca 8443
['', 'cart', 'items.html']
id=7 items.html
```

**8. (2)** One mark per line.

```text
48.0 Mbps
6.0 MB/s
```

**9. (2)** One mark for the output and error; one for the explanation and fix.

```text
5.5
1.5
IndexError: list index out of range
```

On line 3, when `i` is 2: `hops[3]` is outside the bounds (0 to 2). Fix: `range(len(hops) - 1)`.

## Part 2 (16)

**10. (3)** One mark each.

a) A private address works only inside its own network, and many networks reuse the same ones; a public address is unique on the whole internet.

b) Each device has a private address. The router has the one public address and passes messages between the inside devices and the internet, keeping track of which reply goes to which device.

c) IPv4 has only about 4.3 billion addresses (32 bits), fewer than the number of people, let alone devices. IPv6 (128 bits) has enough for every device.

**11. (3)** One mark for what DNS does (turns a name into an IP address); one for the explanation (a computer needs the address before it can connect, and almost every visit starts with a name); one for `socket.gaierror`.

**12. (2)** One mark: a port is a numbered door on a computer, one for each service (80 web, 443 secure web). One mark: every open port is a way in; blocking them stops attackers and worms reaching programs that shouldn't be reachable.

**13. (3)** One mark each: big messages are split so the network can be shared fairly and a lost piece costs little; each router chooses the next step for each packet on its own, so packets take different routes, and sequence numbers let the receiver put them back in order; the receiver notices the gap and asks for that packet again.

**14. (3)** One mark for the right symbols (user and websites as external entities, the program as a process, the log as a store); one mark for arrows in sensible directions; one mark for every arrow labelled (for example: user → program "start"; program → websites "connection request"; websites → program "answer, or nothing"; program → log "time, site, ms"; program → user "summary").

**15. (2)** One mark per correct row, with all five columns (actual and pass or fail may be blank). For example:

| Scenario | Input | Expected | Actual | Pass or fail |
|---|---|---|---|---|
| Boundary: zero is allowed | `"0"` | `0.0` | | |
| Bad: not a number | `"fast"` | `-1` | | |

`"-1"` or `"-0.5"` (just outside) also count as boundary tests.

## Part 3 (14)

**16. (4)** One mark each: a counter starting at 0; a loop over the list; the correct comparison (`>`, not `>=`); `return` (not `print`) after the loop.

```python
def count_over(times, limit):
    """
    Return how many times in the list are over limit.
    """
    count = 0
    for t in times:
        if t > limit:
            count += 1
    return count
```

**17. (4)** One mark each: starts from a real element (index 0, or `times[0]`); a loop over the indexes; the comparison updates the index; returns the *site*, not the time. Using `max()` or `.index(max(...))`: at most 1.

```python
def slowest_site(sites, times):
    """
    Return the site with the highest time, found with a loop.
    """
    slowest = 0
    for i in range(len(times)):
        if times[i] > times[slowest]:
            slowest = i
    return sites[slowest]
```

**18. (6)** One mark each: an input loop that stops on a blank line; `float()` inside `try` with `except ValueError` and a message; `.append()` to a list; the file opened with `"a"` and one speed per line (`str()` or an f-string); the average and highest, the highest with its own loop; *No tests yet.* when the list is empty (no `ZeroDivisionError`).

```python
speeds = []
text = input("Speed in Mbps (blank to stop): ")
while text != "":
    try:
        speeds.append(float(text))
    except ValueError:
        print("That isn't a number.")
    text = input("Speed in Mbps (blank to stop): ")

with open("speeds.txt", "a") as file:
    for s in speeds:
        file.write(str(s) + "\n")

if len(speeds) == 0:
    print("No tests yet.")
else:
    highest = speeds[0]
    for s in speeds:
        if s > highest:
            highest = s
    print("Tests:", len(speeds))
    print("Average:", sum(speeds) / len(speeds))
    print("Highest:", highest)
```

With `48.5`, `fast`, `102`, `87.25`, then a blank line: `That isn't a number.`, then `Tests: 3`, `Average: 79.25`, `Highest: 102.0`; `speeds.txt` gains `48.5`, `102.0`, `87.25`. With only a blank line: `No tests yet.`
