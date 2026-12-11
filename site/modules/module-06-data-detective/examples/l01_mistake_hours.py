names = ["track-08.wav", "lab-pc-07.log"]
stamps = [1667078190, 1788098311]
now = 1788278400    # the sample folder's "today": September 1, 2026

for i in range(len(names)):
    age = (now - stamps[i]) // (60 * 60)
    print(names[i], "is", age, "days old")
