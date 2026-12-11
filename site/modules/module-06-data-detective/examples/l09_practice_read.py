video = [146, 8, 45, 138]

long_days = 0
for m in video:
    if m > 60:
        long_days += 1
print(long_days, "of", len(video), "days over an hour")
print(sum(video) // 60, "hours", sum(video) % 60, "minutes")
