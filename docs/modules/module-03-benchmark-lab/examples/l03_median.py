runs = [0.052, 0.047, 0.081]
runs.sort()
print("Sorted:", runs)
print("Median:", runs[1])
print("Mean:", round(sum(runs) / len(runs), 3))
