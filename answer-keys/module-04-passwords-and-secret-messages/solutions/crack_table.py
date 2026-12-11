# crack_table.py: crack times for different lengths (Module 4, Lesson 7)
# Sample solution.

GUESSES_PER_SECOND = 10_000_000_000


def seconds_to_crack(characters, length):
    """
    Return the seconds needed to try every password of this kind.
    """
    return characters ** length / GUESSES_PER_SECOND


def describe(seconds):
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


print(f"{'Length':<8}{'Digits':<18}{'Small letters':<22}Every key")
for length in range(4, 17, 2):
    print(f"{length:<8}{describe(seconds_to_crack(10, length)):<18}"
          f"{describe(seconds_to_crack(26, length)):<22}"
          f"{describe(seconds_to_crack(94, length))}")
