def top_two(names, sizes):
    top_names = []
    top_sizes = []
    for i in range(len(sizes)):
        spot = 0
        while spot < len(top_sizes) and top_sizes[spot] > sizes[i]:
            spot += 1
        top_names.insert(spot, names[i])
        top_sizes.insert(spot, sizes[i])
        if len(top_sizes) > 2:
            top_names.pop()
            top_sizes.pop()
    return top_names


print(top_two(["a.txt", "b.txt", "c.txt", "d.txt"], [30, 50, 50, 10]))
print(top_two(["x.txt"], [5]))
print(top_two([], []))
