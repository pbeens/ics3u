hops = [3.0, 8.0, 9.0, 30.0]
jumps = []
for i in range(1, len(hops)):
    jumps.append(hops[i] - hops[i - 1])
print(jumps)
print(max(jumps))
