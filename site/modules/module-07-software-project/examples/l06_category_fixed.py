def category_for(name):
    name = name.lower()
    if name.endswith(".jpg") or name.endswith(".png"):
        return "Pictures"
    if name.endswith(".pdf") or name.endswith(".docx"):
        return "Documents"
    return "Other"


tests = [
    ("holiday.jpg", "Pictures"),
    ("essay.docx", "Documents"),
    ("setup.exe", "Other"),
    ("README", "Other"),
    ("TRIP.JPG", "Pictures"),
]
for name, expected in tests:
    actual = category_for(name)
    if actual == expected:
        print("PASS", name)
    else:
        print("FAIL", name, "expected", expected, "got", actual)
