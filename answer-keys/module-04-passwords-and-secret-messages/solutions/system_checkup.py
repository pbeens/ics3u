# system_checkup.py: turns a computer's habits into advice (Module 4, Lesson 10)
# Sample solution.


def ask_days(question):
    """
    Ask until the answer is a whole number of days, and return it.
    """
    answer = input(question).strip()
    while not answer.isdigit():
        answer = input("Please type a whole number of days: ").strip()
    return int(answer)


def ask_yes(question):
    """
    Return True if the answer starts with y.
    """
    return input(question).strip().lower().startswith("y")


problems = 0
if ask_days("Days since the last update? ") > 30:
    print("  Install updates: they fix the holes malware uses.")
    problems += 1
if ask_days("Days since the last backup? ") > 7:
    print("  Back up your files (3-2-1): the only real cure for ransomware.")
    problems += 1
if not ask_yes("Is antivirus turned on? "):
    print("  Turn on antivirus, such as Windows Security.")
    problems += 1
if ask_yes("Do you use an administrator account every day? "):
    print("  Use a standard account for everyday work.")
    problems += 1
if not ask_yes("Do you use a password manager? "):
    print("  A password manager makes long, unique passwords easy.")
    problems += 1
if problems == 0:
    print("Nice work: nothing to fix.")
else:
    print("Problems found:", problems)
