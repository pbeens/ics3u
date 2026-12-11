# Quick Build: Duplicate Finder — Marking Notes

Teacher-only. Sample solution: `solutions/duplicate_finder.py`. Default sample folder (seed 2026).

## Expected result

```text
photos/to-sort/Copy of IMG_1534.png = photos/2025/IMG_1534.png (12420 bytes)
photos/to-sort/Copy of IMG_2207.png = photos/2023/IMG_2207.png (12420 bytes)
photos/to-sort/Copy of IMG_3685.png = photos/2024/IMG_3685.png (49348 bytes)
photos/to-sort/Copy of IMG_7101.png = photos/2025/IMG_7101.png (49348 bytes)
photos/to-sort/Copy of IMG_9947.png = photos/2025/IMG_9947.png (27812 bytes)
photos/to-sort/IMG_6286 (1).png = photos/2025/IMG_6286.png (7028 bytes)
photos/to-sort/IMG_8170 copy.png = photos/2023/IMG_8170.png (27812 bytes)
photos/to-sort/IMG_8956 (1).png = photos/2025/IMG_8956.png (12420 bytes)
projects/report-card/report_card.py = projects/report-card/report card FINAL.py (59 bytes)
projects/report-card/report_card_old.py = projects/report-card/report card FINAL.py (59 bytes)
10 copies; 198726 bytes could be freed
```

10 copies, 198726 bytes. The "original" is the *earlier path in sorted order*, so the pairs depend on sorting the paths first; a program that doesn't sort may report different (but still correct) pairs on different computers. Mark the **count and total** as the check, and accept any consistent choice of original if the student says so.

## What to look for

- A sorted list of full paths from `os.walk()`.
- Files opened with `"rb"` and hashed with `hashlib.sha256()`; no names compared.
- Two parallel lists (hashes seen, first path); `seen.index(digest)` to find the original.
- Output uses `os.path.relpath()`, size, and a final line with the copies and bytes.
- Read-only: nothing deleted, moved, or renamed.

## Common problems

- Comparing sizes, not hashes: finds false copies (`IMG_8956.png` is 12,420 bytes, like `IMG_1534.png`, but different).
- Reading the file in text mode (`"r"`), or hashing the file *name*.
- Empty files: the sample folders have exactly one zero-byte file (`downloads/photos-backup.zip`), so no empty file is a copy of another and the default count (10) doesn't change if a student skips empties (the stretch, which reports 1 skipped). On other folders, two empty files would be reported as copies.
- Reporting both files in a pair as "copies" (a copy count that is twice too big).

## Levels

| | 1–2 | 3 | 4 |
|---|---|---|---|
| Application | some copies, or names compared | every copy by hash with its original and size, and the totals | plus a stretch: empty files handled or a summary by original |
| Thinking | unchecked | checked against the paper plan and two reported pairs | explains why different files almost never share a hash |
| Communication | no header comment | clear names and output | clear and consistent throughout |
