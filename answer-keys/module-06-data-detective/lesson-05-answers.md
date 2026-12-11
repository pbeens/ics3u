# Module 6, Lesson 5 — Answers

**Lesson:** Back It Up and Prove It · **Expectations:** A1.6, A3.1, A4.1, A4.4, C2.3

Teacher-only. Do not publish or link from the site. Every output was produced by running the code with Python 3.11, on a sample folder built with the default seed (2026). A folder listing's **order** depends on the operating system; don't mark order.

## Review

1. `return` hands a value back to the caller and ends the function. Without one, the function gives back `None`.
2. Yes, the same every time. Change one letter and the whole hash is different.
3. So a mistake can't damage anyone's files: reading changes nothing.

## Teach

`l05_backup.py` makes a new zip in `ics3u/backups`, named `sample-folder-` plus today's date. `shutil.make_archive` does the packing. Sample output (macOS; the date, path and size vary):

```text
Made /Users/sam/ics3u/backups/sample-folder-2026-12-14.zip
Size: 4234271 bytes
```

**3-2-1 rule:** 3 copies, on 2 kinds of storage, 1 off-site. It survives a fire (off-site), a stolen laptop (a second device), and a failed drive (a second copy).

## Predict, Then Step

**`l05_dated_names.py`**

```text
sample-folder-2026-09-14.zip
sample-folder-2026-09-15.zip
sample-folder-2026-09-16.zip
```

Year-month-day with leading zeros sorts correctly by name.

**`l05_hash_text.py`**

```text
report 845e91831319
report 845e91831319
Report b6ce788d9786
```

Two lines are the same (same bytes). Only the first part is shown so it fits on a line; the full hash is 64 characters.

## Investigate

**Verify** (`l05_verify.py`): `157 files checked, 0 different` and `Every file in the backup is identical to the original.`

1. Names start with the date (`YYYY-MM-DD`), so sorted order is date order, and the last is the newest.
2. A hash needs the exact bytes. Text mode could change line endings.
3. A zip that held fewer than 157 files would be missing some; the number checked must equal the number in the folder.
4. Any one-letter change gives a completely different fingerprint.

**Pairs** (`l05_hash_pairs.py`, first lines of a longer output):

```text
f85f66776ba6 12420 IMG_1534.png
f85f66776ba6 12420 Copy of IMG_1534.png
8ab6b8267dca 12420 IMG_8956.png
d58b4721a5d4 7028 IMG_6286 (1).png
```

1. They have the same hash (and size). 2. No: same size, different hash, so different contents. 3. Yes, a copy can have any name; the hash finds it.

**Find copies** (`l05_find_copies.py`)

```text
Copy of IMG_1534.png is a copy of IMG_1534.png
3 different files
```

1. `seen` holds the hashes seen so far; `first` holds the name of the first file with each hash. Same index, same file. 2. Whether this file's hash has been seen already; `seen.index(digest)` is where, and `first[where]` is the original. 3. Nothing would change.

**Spot the problem**

*Program A* (`l05_mistake_name.py`)

```text
2026-09-14 saved as sample-folder-backup.zip
2026-09-15 saved as sample-folder-backup.zip
```

1. Every day makes the same name, so each backup overwrites the last. It's a logic error. Fix: put the date in the name.

*Program B* (`l05_mistake_encode.py`)

```text
```

Then it stops with `TypeError: Strings must be encoded before hashing` on line 4.

2. `TypeError` (read the line above): `hashlib` wants bytes, not text. `.encode()` turns text into bytes, as in Module 4.
3. A is a logic error; B is a run-time error.

## Modify

```python
import hashlib

names = ["IMG_1534.png", "notes.txt", "Copy of IMG_1534.png", "IMG_8956.png", "IMG_1534 (1).png"]
contents = [b"photo-1534", b"hello", b"photo-1534", b"photo-8956", b"photo-1534"]
seen = []
first = []
copies = 0
wasted = 0
for i in range(len(names)):
    digest = hashlib.sha256(contents[i]).hexdigest()
    if digest in seen:
        where = seen.index(digest)
        print(names[i], "is a copy of", first[where])
        copies += 1
        wasted += len(contents[i])
    else:
        seen.append(digest)
        first.append(names[i])
print(len(seen), "different files")
print(copies, "copies,", wasted, "bytes")
```

```text
Copy of IMG_1534.png is a copy of IMG_1534.png
IMG_1534 (1).png is a copy of IMG_1534.png
3 different files
2 copies, 20 bytes
```

## Make

Marking notes are in `quick-build-duplicate-finder-marking.md`. Sample solutions: `solutions/duplicate_finder.py` and `solutions/backup.py`. Expected default result: 10 copies, 198726 bytes.

## Exit ticket

```text
True False 64
```

`True False 64`: same bytes, same hash; a trailing space changes everything; SHA-256 is 64 hex characters.

## Practice programs

See `practice-answers.md`.
