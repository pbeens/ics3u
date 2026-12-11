times = []
try:
    print("Average:", sum(times) / len(times))
except ValueError:
    print("No times yet.")
