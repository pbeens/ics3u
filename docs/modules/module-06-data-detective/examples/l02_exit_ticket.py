sizes = [220, 0, 54, 1308]

count = 0
smallest = sizes[0]
for size in sizes:
    if size > 100:
        count += 1
    if size < smallest:
        smallest = size
print(count, smallest)
