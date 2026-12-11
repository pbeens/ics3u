# Module 4, Lesson 10 — Answers

**Lesson:** Malware and a Protection Plan · **Expectations:** A3.1, A4.4, C2.2

Teacher-only. Do not publish or link from the site.

## Review

1. 26 (25 that change anything). Few enough to try them all.
2. Hashes can't be turned back into passwords, so a breach doesn't reveal them directly.
3. `photos.zip`; `True`.

## Teach

Malware table (sample):

| Kind | How it gets in | One defence |
|---|---|---|
| Virus | A file or program you run | Antivirus; don't run unknown files |
| Worm | Spreads by itself over a network | Updates |
| Trojan horse | Pretends to be something useful | Official stores only |
| Spyware | Bundled with downloads, or a Trojan | Antivirus; careful installs |
| Adware | Bundled with free software | Read install screens; official stores |
| Ransomware | Email attachments, unpatched systems | 3-2-1 backups; updates |
| Malicious macro | `.docm`/`.xlsm` attachments | Never *Enable content* on unexpected files |

**File types** (`l10_file_types.py`)

```text
essay.docx        Probably fine
invoice.pdf.exe   Careful!
photos.zip        Careful!
budget.xlsm       Careful!
```

1. It's really a program (`.exe`); Windows may hide `.exe` and show `invoice.pdf`.
2. So `INVOICE.EXE` is caught too.
3. A zip file can hide anything, including programs.

## Predict, Then Step (`l10_link_check.py`)

```text
Uses HTTPS: False
Real site: secure-login.mybank.example.net
Belongs to mybank.ca: False
```

`start` is just after `//`; `end` is the next `/`. The real owner is `example.net`.

## Investigate

**Real or fake?** `canada.ca` (real); `account-check.info`; `paypa1.com` (a 1, not an l, and no HTTPS); `security-alert.co`.

**Checkup** (`l10_checkup.py`)

```text
Install updates: it's been 45 days.
Back up your files: it's been 200 days.
Use a standard account for everyday work.
```

It checks updates, backups, and accounts. A program can't easily check habits such as clicking links or enabling macros.

## Modify

1. For example `days_since_update = 10`, `days_since_backup = 3`, `uses_admin_account = False`.
2. `if not has_antivirus: print("Turn on antivirus.")`
3. `if password_reused: print("Use a different password for every site: try a password manager.")`

## Make: System Checkup

Sample solution: `solutions/system_checkup.py`. With answers `45`, `x`, `200`, `n`, `y`, `n` it prints five pieces of advice and `Problems found: 5`; with good answers, `Nice work: nothing to fix.`

## Exit Ticket

```text
login.example.ca.evil.net
False
```
