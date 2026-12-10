import os

cores = os.cpu_count()
print(f"Cores: {cores}")
print(f"Programs at full speed at once: {cores}")
print(f"Each core's share of the work: {100 / cores:.1f}%")
print(f"With twice as many cores: {cores * 2}")
