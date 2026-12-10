who = input("Who is it for (gamer, coder, or grandparent)? ")
who = who.strip().lower()
if who == "gamer":
    print("Monitor: 27 in, 144 Hz or faster")
    print("Also: wired mouse, headset with a microphone")
elif who == "coder":
    print("Monitor: two 24 in screens, or one 27 in at 2560 x 1440")
    print("Also: a comfortable keyboard")
elif who == "grandparent":
    print("Monitor: 24 in, with large text set in the system settings")
    print("Also: a webcam for video calls, and simple speakers")
else:
    print("Sorry, I only know gamers, coders, and grandparents.")
