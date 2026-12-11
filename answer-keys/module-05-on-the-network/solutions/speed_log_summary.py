# speed_log_summary.py: summarizes a week of evening speed tests.
# Sample solution, Module 5 Quick Build (Lesson 4).

SPEEDS = [48.5, 102.0, 87.25, 12.0, 95.5, 8.75, 110.0]    # Mbps, one per day
TARGET = 25    # the slowest speed that's good enough for video calls

count = 0
total = 0
for speed in SPEEDS:
    count += 1
    total += speed

fastest = 0    # indexes, so the day can be found
slowest = 0
for i in range(len(SPEEDS)):
    if SPEEDS[i] > SPEEDS[fastest]:
        fastest = i
    if SPEEDS[i] < SPEEDS[slowest]:
        slowest = i

below_days = []
for i in range(len(SPEEDS)):
    if SPEEDS[i] < TARGET:
        below_days.append(i + 1)

print("Tests:", count)
print(f"Average: {total / count:.2f} Mbps")
print(f"Fastest: {SPEEDS[fastest]} Mbps (day {fastest + 1})")
print(f"Slowest: {SPEEDS[slowest]} Mbps (day {slowest + 1})")
days = ", ".join(str(d) for d in below_days)
print(f"Below {TARGET} Mbps: {len(below_days)} (days {days})")
