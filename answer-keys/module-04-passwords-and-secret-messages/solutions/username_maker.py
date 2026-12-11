# username_maker.py: makes a username from a name and graduation year
# Sample solution (Module 4, Lesson 4 Quick Build).

first = input("First name: ").strip()
last = input("Last name: ").strip()
year = input("Graduation year: ").strip()

clean_last = last.replace(" ", "").replace("-", "").replace("'", "")

if not (year.isdigit() and len(year) == 4):
    print("The year must be four digits, like 2029.")
elif not (first.isalpha() and clean_last.isalpha()):
    print("Names can only have letters, spaces, hyphens, and apostrophes.")
else:
    username = (first[0] + clean_last[:6] + year[-2:]).lower()
    print("Your username is:", username)
