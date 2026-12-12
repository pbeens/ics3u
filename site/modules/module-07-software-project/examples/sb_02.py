used = 450
total = 500
percent = used / total * 100
if percent >= 90:
    print("Almost full")
elif percent >= 50:
    print("Half full")
else:
    print("Plenty of room")
print(f"{percent:.1f}%")
