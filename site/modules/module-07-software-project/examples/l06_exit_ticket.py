def category_for(name):
    if name.endswith(".png"):
        return "Pictures"
    return "Other"


print(category_for("a.png"))
print(category_for("a.PNG"))
print(category_for(""))
