# Module 5, Lesson 7 — Answers

**Lesson:** Downloading a Web Page · **Expectations:** A1.2, A3.1, A4.1, A4.4

Teacher-only. Do not publish or link from the site.

## Review

1. `"w"` empties the file first (or creates it); `"a"` adds to the end and keeps what's there.
2. 8 bits in a byte; 8 megabits in 1 megabyte.
3. `6`.

## Teach

`l07_download_speed.py` runs only on a real computer; its results change every run. A small page measures mostly the time to connect, not the line's real speed, which is why speed tests download large files.

**`l07_megabits.py`**

```text
20.0 megabits
25.0 Mbps
```

## Predict, Then Step (`l07_split_by_hand.py`)

1. `6`; `start` is `8`.
2. The first `/` after the site, at index 22: the start of the path.
3. Output:

```text
https
www.example.ca
/news/today.html
```

`start - 3` skips back over `://` to end the slice just before the colon.

## Investigate

**`urlparse`** (`l07_urlparse.py`)

```text
https
www.example.ca 8080
/news/today.html
day=mon
```

1. The port and the query. (By hand, `www.example.ca:8080` would come out as the site.)
2. A port is a numbered door on the server for one service (Lesson 8). The query passes extra information to the page.
3. It handles every case (ports, queries, no path, capitals) and is already tested. By hand is useful for learning how it works, or in a language without such a module.

**A path is a list of folders** (`l07_path_list.py`)

```text
['', 'courses', 'ics3u', 'module-05', 'index.html']
index.html 5
```

**Spot the problem**

- Program A (`l07_mistake_bytes.py`): `Speed: 2.5 Mbps`. That's megabytes per second; it's missing `* 8`. Fix line 3: `mbps = size_bytes * 8 / 1_000_000 / seconds` (`20.0 Mbps`).
- Program B (`l07_mistake_no_path.py`): `Site: example.c`. With no `/` after the site, `find()` gives `-1`, and a slice ending at `-1` stops one character before the end.
- Fix:

```python
end = url.find("/", start)
if end == -1:
    end = len(url)
print("Site:", url[start:end])
```

## Modify

1. 50 MB is 400 megabits; at 25 Mbps that's `16.0` seconds.
2. `print(size_bytes / 1_000_000 / seconds, "MB/s")` gives `3.125 MB/s`.
3. `85 / 100 * 100` is `85.0` percent.

## Make

See `quick-build-web-address-splitter-marking.md`.

## Exit Ticket

```text
False games.example.com
list.html
```
