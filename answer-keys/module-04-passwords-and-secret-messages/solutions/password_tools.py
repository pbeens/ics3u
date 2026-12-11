# password_tools.py: my password toolkit (Module 4 Assignment)
# Name: Sample solution (teacher)
# Date: 2026-12-10
#
# ===== Part A: Read =====
# Answer the Part A questions here, in comments.
# 1.
# 2.
# 3.
# 4.
# 5.
# 6.
#
# ===== Part B: Write =====
# This file is a module: it holds functions and doesn't run anything
# by itself. password_app.py imports it.

import secrets

COMMON = ["password", "123456", "qwerty", "letmein", "iloveyou",
          "admin", "welcome", "monkey", "dragon", "football"]
GUESSES_PER_SECOND = 10_000_000_000
WORDS = ["apple", "river", "candle", "orbit", "maple", "tiger", "violin",
         "ladder", "comet", "garden", "pencil", "harbour", "lemon", "rocket",
         "canyon", "button", "forest", "island", "marble", "puzzle"]


def has_digit(text):
    """
    Return True if text contains a digit.
    """
    for ch in text:
        if ch.isdigit():
            return True
    return False


def has_upper(text):
    """
    Return True if text contains a capital letter.
    """
    for ch in text:
        if ch.isupper():
            return True
    return False


def has_lower(text):
    """
    Return True if text contains a small letter.
    """
    for ch in text:
        if ch.islower():
            return True
    return False


def has_symbol(text):
    """
    Return True if text contains anything that isn't a letter or digit.
    """
    for ch in text:
        if not ch.isalnum():
            return True
    return False


def score(password):
    """
    Return a strength score from 0 to 6.
    0 if the password is in COMMON (ignoring capitals).
    Otherwise one point each for: 8 or more characters; 12 or more
    characters; a digit; a capital letter; a small letter; a symbol.
    """
    if password.lower() in COMMON:
        return 0
    points = 0
    if len(password) >= 8:
        points += 1
    if len(password) >= 12:
        points += 1
    if has_digit(password):
        points += 1
    if has_upper(password):
        points += 1
    if has_lower(password):
        points += 1
    if has_symbol(password):
        points += 1
    return points


def character_pool(password):
    """
    Return how many different characters an attacker must try for
    each position: add 10 if it has a digit, 26 for capitals, 26 for small
    letters, and 32 for symbols.
    """
    pool = 0
    if has_digit(password):
        pool += 10
    if has_upper(password):
        pool += 26
    if has_lower(password):
        pool += 26
    if has_symbol(password):
        pool += 32
    return pool


def crack_seconds(password):
    """
    Return the seconds needed to try every password of this length
    and character pool, at GUESSES_PER_SECOND.
    """
    return character_pool(password) ** len(password) / GUESSES_PER_SECOND


def describe_time(seconds):
    """
    Return a number of seconds in friendly units.
    """
    if seconds < 60:
        return f"{seconds:.1f} seconds"
    elif seconds < 3600:
        return f"{seconds / 60:.1f} minutes"
    elif seconds < 86400:
        return f"{seconds / 3600:.1f} hours"
    elif seconds < 31_536_000:
        return f"{seconds / 86400:.1f} days"
    return f"{seconds / 31_536_000:,.0f} years"


def make_passphrase(count):
    """
    Return count random words from WORDS joined with hyphens, such
    as "maple-rocket-island-comet". Use secrets.choice(), not random.
    """
    phrase = secrets.choice(WORDS)
    for i in range(count - 1):
        phrase = phrase + "-" + secrets.choice(WORDS)
    return phrase
