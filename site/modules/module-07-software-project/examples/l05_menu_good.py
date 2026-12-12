# Same program, clear interface.
def show_menu():
    print("Downloads Organizer")
    print("  1. Show what I would move (nothing changes)")
    print("  2. Show a summary of my Downloads folder")
    print("  3. Quit")


def respond(choice):
    if choice == "1":
        return "Plan: 5 files to Pictures, 3 to Documents. Nothing was moved."
    if choice == "2":
        return "12 files in 4 types: 5 pictures, 3 documents, 2 music, 2 other."
    if choice == "3":
        return "Goodbye."
    return "Please type 1, 2, or 3. You typed '" + choice + "'."


show_menu()
for choice in ["2", "7"]:
    print("Your choice:", choice)
    print(respond(choice))
