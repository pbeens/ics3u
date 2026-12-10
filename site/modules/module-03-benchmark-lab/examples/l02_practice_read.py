sizes_mb = [120, 45, 300, 15]
total = 0
big = 0
for size in sizes_mb:
    total += size
    if size >= 100:
        big += 1
print("Total MB:", total)
print("Big files:", big)
