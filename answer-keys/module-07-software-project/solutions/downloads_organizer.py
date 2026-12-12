# downloads_organizer.py: reference project (teacher copy, Module 7).
# A dry-run organizer: it shows where each file WOULD go and never moves one.
#
# Specification (from the interview with Mr. Ruiz):
#   1. Show where every file in a folder would go, by type.
#   2. Show a summary: how many files in each folder.
#   3. Never delete or move anything.
#   4. Clear messages: say what was typed when it is wrong.

import os

PICTURES = [".jpg", ".jpeg", ".png", ".gif"]
DOCUMENTS = [".pdf", ".docx", ".txt", ".csv", ".md"]
MUSIC = [".mp3", ".wav"]
FOLDERS = ["Pictures", "Documents", "Music", "Other"]


def category_for(name):
    """
    Return the folder a file belongs in, from the end of its name.
    """
    name = name.lower()
    for ending in PICTURES:
        if name.endswith(ending):
            return "Pictures"
    for ending in DOCUMENTS:
        if name.endswith(ending):
            return "Documents"
    for ending in MUSIC:
        if name.endswith(ending):
            return "Music"
    return "Other"


def list_files(folder):
    """
    Return the sorted names of the files (not folders) in a folder, or None
    if the folder cannot be read.
    """
    try:
        entries = sorted(os.listdir(folder))
    except OSError:
        return None
    return [e for e in entries if os.path.isfile(os.path.join(folder, e))]


def plan_moves(names):
    """
    Return a list of destination folders, one for each file name.
    """
    destinations = []
    for name in names:
        destinations.append(category_for(name))
    return destinations


def show_plan(names, destinations):
    """
    Print the plan. Moves nothing.
    """
    for i in range(len(names)):
        print(f"  {names[i]} -> {destinations[i]}")
    print("Nothing was moved.")


def show_summary(destinations):
    """
    Print how many files would go in each folder.
    """
    for folder in FOLDERS:
        print(f"  {folder}: {destinations.count(folder)}")


def show_menu():
    """
    Print the menu.
    """
    print("Downloads Organizer")
    print("  1. Show what I would move (nothing changes)")
    print("  2. Show a summary of my folder")
    print("  3. Quit")


def main():
    """
    Ask for a folder, then run the menu until the user quits.
    """
    folder = input("Folder to look at (press Enter for your Downloads): ").strip()
    if folder == "":
        folder = os.path.join(os.path.expanduser("~"), "Downloads")
    names = list_files(folder)
    if names is None:
        print("I can't read that folder:", folder)
        return
    destinations = plan_moves(names)
    while True:
        show_menu()
        choice = input("Your choice: ").strip()
        if choice == "1":
            show_plan(names, destinations)
        elif choice == "2":
            show_summary(destinations)
        elif choice == "3":
            print("Goodbye.")
            return
        else:
            print("Please type 1, 2, or 3. You typed '" + choice + "'.")


main()
