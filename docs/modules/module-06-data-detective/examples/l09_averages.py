# The same week, in minutes.
gaming = [168, 170, 76, 68, 91, 43, 13]
video = [146, 8, 45, 138, 32, 47, 192]

total_gaming = 0
total_video = 0
for i in range(len(gaming)):
    total_gaming += gaming[i]
    total_video += video[i]
print("Gaming:", round(total_gaming / len(gaming) / 60, 1), "hours a day")
print("Video:", round(total_video / len(video) / 60, 1), "hours a day")
