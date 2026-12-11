names = ["My Essay FINAL (2).txt", "math", "README.md"]
sizes = [242, 0, 54]
is_file = [True, False, True]

for i in range(len(names)):
    if is_file[i]:
        print(names[i], sizes[i], "bytes")
    else:
        print("[folder]", names[i])
