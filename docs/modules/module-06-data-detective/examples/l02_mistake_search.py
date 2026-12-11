names = ["track-01.wav", "track-03.wav", "track-05.wav"]
wanted = "track-03.wav"

for name in names:
    if name == wanted:
        print("Found", wanted)
    else:
        print(wanted, "is not here")
