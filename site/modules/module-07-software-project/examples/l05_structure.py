# Structure chart: main -> category_for, plan_moves, show_plan
def category_for(name):
    """Return the folder a file belongs in, from its name."""
    name = name.lower()
    if name.endswith(".jpg") or name.endswith(".png"):
        return "Pictures"
    if name.endswith(".pdf") or name.endswith(".docx"):
        return "Documents"
    return "Other"


def plan_moves(names):
    """Return a list of destination folders, one for each file name."""
    destinations = []
    for name in names:
        destinations.append(category_for(name))
    return destinations


def show_plan(names, destinations):
    """Print the plan. Moves nothing."""
    for i in range(len(names)):
        print(names[i], "->", destinations[i])


def main():
    names = ["trip.JPG", "essay.docx", "setup.exe"]
    show_plan(names, plan_moves(names))


main()
