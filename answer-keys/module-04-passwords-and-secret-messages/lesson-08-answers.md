# Module 4, Lesson 8 — Answers

**Lesson:** How Websites Store Passwords · **Expectations:** A1.2, A3.1, A4.1, A4.4

Teacher-only. Do not publish or link from the site.

## Review

1. 10,000; 100,000.
2. `b'Hi'`: 2 bytes.
3. 4 bits; 256 bits.

## Teach

**Hash** (`l08_hash.py`)

```text
a93f3f9cb9e641d7c4be578d2ab043f5a585323cc9aa78649119748dd58cb327
64 hex digits = 256 bits
```

**Avalanche** (`l08_avalanche.py`)

```text
tiger42 a93f3f9cb9e641d7
tiger43 91cb191fa4ed7eef
Tiger42 d5dce10a6b441655
```

## Predict, Then Step (`l08_login.py`, typing `tiger42`)

1. The hash of the password; it doesn't know the password.
2. The hash of what was typed with the stored hash.
3. `Wrong password.`: a different input gives a completely different hash.

Output: `Welcome back!`

## Investigate

**Salt** (`l08_salt.py`)

```text
Ana: 413a7a80f872176e
Ben: ebd21b8dfd8b4cbc
```

**Breaches and reuse**

1. The common ones: attackers hash a list of popular passwords and look for matching hashes.
2. Log in to the email with it, then reset the passwords of every other account.
3. A password manager makes a different strong password for every site, so one leak opens one account. Multi-factor authentication needs a second thing (a code on your phone), so a leaked password alone isn't enough.

**Spot the problem**

- Program A (`l08_mistake_encode.py`): `Hashing...`, then `TypeError: Strings must be encoded before hashing` on line 5. Fix: `hashlib.sha256(password.encode("utf-8"))`.
- Program B (`l08_mistake_compare.py`): `Wrong password.` Line 6 compares the typed password with a hash. Fix: `if hashlib.sha256(attempt.encode("utf-8")).hexdigest() == STORED:`. Test row: *right password*, `tiger42`, expected `Welcome back!`.

## Modify

1. Usually none or almost none of the first 16 digits match (any match is chance).
2. No: always 64 hex digits.
3. It works: `e3b0c44298fc1c14...`, 64 hex digits.

## Make: Login Demo

Sample solution: `solutions/login_demo.py`. The salt and hash change every run. Right on the third try:

```text
Log in. Password: Wrong password.
Log in. Password: Wrong password.
Log in. Password: Welcome back!
```

Never right: three `Wrong password.` lines, then `Account locked.`. Check that the program stores only the salt and hash, and hashes each attempt with the same salt.

## Exit Ticket

```text
True
64
```
