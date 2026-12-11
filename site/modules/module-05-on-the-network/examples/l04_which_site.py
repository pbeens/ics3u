sites = ["school.example.ca", "games.example.com", "news.example.org"]
times = [12.5, 48.0, 30.25]
best = 0
for i in range(len(times)):
    if times[i] < times[best]:
        best = i
print("Fastest:", sites[best], times[best], "ms")
