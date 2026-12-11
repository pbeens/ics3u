names = ["a.png", "b.png", "c.png", "d.png"]
sizes = [500, 500, 900, 500]

top_names = []
top_sizes = []
for i in range(len(sizes)):
    spot = 0
    while spot < len(top_sizes) and top_sizes[spot] >= sizes[i]:
        spot += 1
    top_names.insert(spot, names[i])
    top_sizes.insert(spot, sizes[i])
    if len(top_sizes) > 3:
        top_names.pop()
        top_sizes.pop()
print(top_names)
print(top_sizes)
