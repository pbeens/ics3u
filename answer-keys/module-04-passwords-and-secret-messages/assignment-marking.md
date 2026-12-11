# Module 4 Assignment: Password Toolkit — Marking Notes

**Expectations:** A3.1, A3.2, A4.4, B2.3, B4.4, C2.2

Teacher-only. Do not publish or link from the site.

## Part A (`m04_assignment_read.py`)

1. Line 3: is there a capital? `password.lower()` changes capitals, so it's different from the original only if there's a capital. Line 5: is there a small letter? Same idea with `.upper()`.
2. `5 characters, 1 of 3 kinds`
3. `7 characters, 3 of 3 kinds`. The loop runs 6 times (`T`, `i`, `g`, `e`, `r`, `4`): `break` ends it at the first digit.
4. `2 characters, 1 of 3 kinds`. Digits have no capital or small form, so `.lower()` and `.upper()` leave `"42"` unchanged.
5. `9 characters, 6 of 3 kinds`: without `break`, every digit adds 1 (four digits + capital + small = 6). The count should be of *kinds*, not digits.
6. For example: `Ab1` gets 3 of 3 but has only 3 characters (62³ ≈ 238,000 guesses, instant); `purple ocean lamp river` gets 1 of 3 but is 23 characters long. Length multiplies the possibilities far more than kinds do (Lesson 7).

## Part B checklist

| Requirement | Look for |
|---|---|
| Headers | Name and date in both files |
| DONE functions | `has_digit`, `has_upper`, `has_lower`, `has_symbol`, `describe_time` unchanged |
| `score()` | Common check with `.lower()` first, returning 0; six points using the `has_` functions. `score("Tiger42!")` → 5; `score("Tiger42!Tiger")` → 6; `score("LetMeIn")` → 0 |
| `character_pool()` | 10 + 26 + 26 + 32 as present. `"tiger"` → 26; `"Tiger42!"` → 94 |
| `crack_seconds()` | `character_pool(password) ** len(password) / GUESSES_PER_SECOND`. `"abc"` → `1.7576e-06` |
| `make_passphrase()` | `secrets.choice(WORDS)`, `count` words joined with `-`; `make_passphrase(4).count("-")` → 3 |
| Docstrings | Kept on every function |
| `password_app.py` | `import password_tools as tools`; option 1 prints score, crack time with `describe_time()`, and two or more tips based on what's missing; option 2 prints a four-word passphrase and its crack time; no function copied in |

Sample solutions: `solutions/password_tools.py` and `solutions/password_app.py`. With `Tiger42!`:

```text
Score: 5 out of 6
Time to crack: 7.1 days
Tip: longer is stronger. Aim for 12 or more characters.
Tip: a passphrase of four random words is long and easy to remember.
```

A four-word passphrase from the skeleton's list is usually about 26 characters with a pool of 58, giving a crack time of the order of 10²⁸ years.

## Part C: test plan

Check values for `score()` (sample solution):

| Input | Expected |
|---|---|
| `LetMeIn` | 0 |
| `tigers7` (7 characters) | 2 |
| `tigers42` (8) | 3 |
| `abcdefghijk` (11) | 2 |
| `abcdefghijkl` (12) | 3 |
| `ABCDEFGH` | 2 |
| `12345678` | 2 |
| `!!!!!!!!` | 2 |
| `Tiger42!Tiger` | 6 |

Look for: expected values that weren't copied from the output (rows with *Fail* and an explanation are a good sign), the boundaries at 7/8 and 11/12, and a passphrase test of something fixed (hyphen count or number of words).

## Part D: protection plan

Look for: a described device and users (no personal information); eight or more parts, each with what, how often, and what it protects against; the 3-2-1 rule explained; five malware terms used correctly; an "if something goes wrong" section (for example: disconnect from the network, run a full antivirus scan, change passwords from a different device, restore from backup, ask an adult or IT for help).

Level 4 plans are clearly fitted to the device: for example, a shared family laptop gets separate standard accounts, a phone gets automatic updates and a screen lock, and backups name a real place (a cloud service or a drive kept elsewhere).
