hops = ["home router", "school board", "Toronto exchange", "Chicago", "website"]
ms = [1.2, 4.8, 9.5, 21.0, 22.4]
slowest = 1
for i in range(1, len(ms)):
    if ms[i] - ms[i - 1] > ms[slowest] - ms[slowest - 1]:
        slowest = i
print("Biggest jump: to", hops[slowest], round(ms[slowest] - ms[slowest - 1], 1), "ms")
