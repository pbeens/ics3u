total = 0
try:
    for text in ["20", "oops", "30"]:
        total += int(text)
except ValueError:
    print("Skipped a bad value")
print("Total:", total)
