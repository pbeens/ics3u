# Module 5, Lesson 9 — Answers

**Lesson:** How the Internet Works · **Expectations:** A1.6, B1.1, B2.4, D2.1

Teacher-only. Do not publish or link from the site.

## Review

1. A numbered door on a computer, one for each service; `https` uses 443.
2. Turns a site name into an IP address.
3. `"TWO"`.

## Teach

**`l09_packets.py`**

```text
['MEET', ' AT ', 'NOON']
3 packets
```

**`l09_reassemble.py`**

```text
['MEET', ' AT ', 'NOON']
MEET AT NOON
```

## Predict, Then Step (`l09_lost_packet.py`)

1. Expected 0 to 4; arrived 0, 1, 3, 4.
2. 5 times (once for each expected packet).
3. `Resend: [2]`

## Investigate

**netsim**: every packet needs a source and a destination address (and, in later levels, a sequence number and a type). Lost packets have to be noticed and sent again. Flooding a computer slows or stops it: a denial-of-service attack.

**A data flow diagram**

1. The two DNS arrows (site name, IP address). Without an address, nothing else can happen.
2. Between the routers and the web server (on the server's network), and on your own computer, between it and the routers.
3. Encryption (the `s` in `https`), caching, more routers, the return trip to DNS for every new site, and so on.

**Where's the delay?** (`l09_route.py`): `Biggest jump: to Chicago 11.5 ms`.

1. The time for that one hop alone: the total to this hop minus the total to the hop before.
2. It's the longest distance (Toronto to Chicago is about 700 km of cable, and cables rarely run straight).
3. Each jump needs the hop before it; `ms[0] - ms[-1]` would subtract the *last* element, which is meaningless.

## Modify

1. `['MEE', 'T A', 'T N', 'OON']`, 4 packets.
2. `for n in range(len(packets)): print(n, packets[n])` gives `0 MEET`, `1  AT `, `2 NOON`.
3. Full only if the length is a multiple of 4.

## Make

The diagram: You (external entity) → Browser → DNS server → Browser → Routers → Web server, with a page-files store beside the web server, and the return path. Every arrow labelled. The `http`/`https` note goes on the request and page arrows (encrypted or not); the firewall note between the routers and the web server, or at the home router.

## Exit Ticket

```text
['ABC', 'DEF', 'G'] 3
```
