# Quick Build: Storage Unit Converter — Marking Notes

**Module 2, after Lesson 2** · **Expectations:** A1.3, A1.4, B1.1

Teacher-only. Do not publish or link from the site.

## Quick checklist

| Requirement | Look for |
|---|---|
| Header comment | Name, date, what the program does |
| Constants | `KB`, `MB`, `GB`, `TB` with `1000 **`, and binary versions with `1024 **`; not typed-out numbers like `1073741824` |
| Bytes to units | All four units, both ways (decimal and binary) |
| Other direction | GB (or TB) to bytes |
| `//` and `%` | Each used at least once, sensibly (whole units and a remainder) |
| Labels and rounding | Every number labelled; `:.1f`, `:,`, or similar |
| Output comment | Output pasted at the bottom |

## Check values

| Bytes | Decimal GB | Binary GB |
|---|---|---|
| 1,000,000,000,000 | 1,000 | 931.3 |
| 2,000,000,000,000 | 2,000 | 1,862.6 |
| 500,000,000,000 | 500 | 465.7 |

## Levels

- **Level 3:** correct conversions both ways, decimal and binary, with constants, `//`, and `%`.
- **Level 4:** also a clear, lined-up table, and a comment explaining why the two answers differ.
- **Level 1–2:** runs, but wrong conversions, one direction only, or no constants.

## Common slips

- `1024 * 3` or `1024 ^ 3` instead of `1024 ** 3` (the Lesson 2 trap). Check that 1 TB gives 931.3.
- Multiplying when they should divide (bytes to GB is `/ GB`).
- Mixing decimal and binary in one column.
- Using `//` for every conversion, so a 500 MB file shows `0 GB`. Fine for the "whole units" line only.

## Sample solution

```python
# Storage Unit Converter (Quick Build, Module 2 Lesson 2)
# Name: Sample Solution
# Date: 2026-12-10
# Converts bytes to KB, MB, GB, and TB, the box's way (1000) and
# the operating system's way (1024), then converts GB back to bytes.

KB = 1000
MB = 1000 ** 2
GB = 1000 ** 3
TB = 1000 ** 4
KIB = 1024
MIB = 1024 ** 2
GIB = 1024 ** 3
TIB = 1024 ** 4

drive_bytes = 2 * TB    # change this to test other sizes
phone_gb = 256          # change this to test the other direction

print("=== Storage Unit Converter ===")
print()
print(f"{drive_bytes:,} bytes is:")
print(f"{'Unit':<6}{'Decimal (1000)':>16}{'Binary (1024)':>17}")
print(f"{'KB':<6}{drive_bytes / KB:>16,.0f}{drive_bytes / KIB:>17,.0f}")
print(f"{'MB':<6}{drive_bytes / MB:>16,.0f}{drive_bytes / MIB:>17,.0f}")
print(f"{'GB':<6}{drive_bytes / GB:>16,.1f}{drive_bytes / GIB:>17,.1f}")
print(f"{'TB':<6}{drive_bytes / TB:>16,.1f}{drive_bytes / TIB:>17,.1f}")
print()
print(f"In whole GB: {drive_bytes // GB:,} GB and {drive_bytes % GB // MB:,} MB left over")
print(f"{phone_gb} GB is {phone_gb * GB:,} bytes")
# The two columns differ because a binary GB (1024 ** 3 bytes) is about
# 7% bigger than a decimal one, so the same bytes make fewer of them.
```

Output:

```text
=== Storage Unit Converter ===

2,000,000,000,000 bytes is:
Unit    Decimal (1000)    Binary (1024)
KB       2,000,000,000    1,953,125,000
MB           2,000,000        1,907,349
GB             2,000.0          1,862.6
TB                 2.0              1.8

In whole GB: 2,000 GB and 0 MB left over
256 GB is 256,000,000,000 bytes
```
