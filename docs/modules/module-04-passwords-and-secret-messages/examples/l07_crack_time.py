GUESSES_PER_SECOND = 10_000_000_000    # a fast password-cracking computer


def seconds_to_crack(characters, length):
    return characters ** length / GUESSES_PER_SECOND


def describe(seconds):
    if seconds < 60:
        return f"{seconds:.1f} seconds"
    elif seconds < 3600:
        return f"{seconds / 60:.1f} minutes"
    elif seconds < 86400:
        return f"{seconds / 3600:.1f} hours"
    elif seconds < 31_536_000:
        return f"{seconds / 86400:.1f} days"
    return f"{seconds / 31_536_000:,.0f} years"


for length in [6, 8, 10, 12]:
    print(length, "characters:", describe(seconds_to_crack(62, length)))
