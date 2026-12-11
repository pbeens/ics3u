# Keep the two biggest of four files from sample-folder/data.
sizes = [1308, 2303, 692, 7895]

top = []
for size in sizes:
    spot = 0
    while spot < len(top) and top[spot] > size:
        spot += 1
    top.insert(spot, size)
    if len(top) > 2:
        top.pop()
print(top)
