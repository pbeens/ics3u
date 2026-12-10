import os
import platform
import sys
import time

print("Machine:", platform.machine())
print("System: ", platform.system())
print("Cores:  ", os.cpu_count())
print("Python: ", platform.python_implementation(), sys.version.split()[0])

start = time.perf_counter()
for i in range(1_000_000):
    pass
print(f"Count to a million: {time.perf_counter() - start:.3f} s")
