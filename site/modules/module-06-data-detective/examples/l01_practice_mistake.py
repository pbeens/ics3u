names = ["track-01.wav", "track-02.wav", "track-03.wav"]
sizes = [348706, 282854]

for i in range(len(names)):
    print(names[i], sizes[i] // 1000, "KB")
