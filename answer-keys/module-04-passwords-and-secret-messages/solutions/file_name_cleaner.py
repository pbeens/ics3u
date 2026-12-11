# file_name_cleaner.py: turns messy file names into clean ones
# Sample solution (Module 4, Lesson 5 Quick Build), including the stretch.

SPACE_REPLACEMENT = "-"


def keep_char(ch):
    """
    Return True if ch is a letter, a digit, a hyphen, or a dot.
    """
    return ch.isalnum() or ch == "-" or ch == "."


def clean_name(filename):
    """
    Return filename in small letters, with spaces turned into hyphens and
    every other unwanted character removed.
    """
    result = ""
    for ch in filename.strip().lower():
        if ch == " ":
            result += SPACE_REPLACEMENT
        elif keep_char(ch):
            result += ch
    while "--" in result:
        result = result.replace("--", "-")
    while result.startswith("-"):
        result = result[1:]
    while result.endswith("-"):
        result = result[:-1]
    return result


tests = ["My Essay FINAL (2).docx", "IMG_2041 copy.JPG", "budget!!.xlsx",
         "notes.txt", "Report - Draft.pdf", "  Two  Spaces.txt"]
print(f"{'Before':<29}After")
for name in tests:
    print(f"{name:<29}{clean_name(name)}")
