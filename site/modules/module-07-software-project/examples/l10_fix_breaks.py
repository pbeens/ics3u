# A fix for tests C and D, added at the top. Did it break anything?
def category_for(name):
    name = name.lower()
    if name.endswith(".jpg") or name.endswith(".png"):
        return "Pictures"
    if name.endswith(".docx") or ".pdf" in name:
        return "Documents"
    return "Other"


tests = [
    ("A", "holiday.jpg", "Pictures"),
    ("B", "essay.docx", "Documents"),
    ("C", "notes.pdf", "Documents"),
    ("D", "photo.png", "Pictures"),
    ("E", "setup.exe", "Other"),
    ("F", "archive.pdf.exe", "Other"),
    ("G", "pdf", "Other"),
]
failed = 0
for test_id, name, expected in tests:
    actual = category_for(name)
    result = "pass" if actual == expected else "FAIL"
    if result == "FAIL":
        failed += 1
    print(test_id, name, expected, actual, result)
print(failed, "of", len(tests), "tests failed")
