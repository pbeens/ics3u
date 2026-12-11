"""
password_tools: functions for checking passwords (Module 4, Lesson 6).
Import it from a program in the same folder:
    import l06_password_tools as tools
"""

COMMON = ["password", "123456", "qwerty", "letmein", "iloveyou"]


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
    Return a strength score from 0 (common) to 5.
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
    if has_symbol(password):
        points += 1
    return points
