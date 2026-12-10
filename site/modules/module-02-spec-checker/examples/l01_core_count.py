import os
import platform

cores = os.cpu_count()
print("CPU type:", platform.machine())
print("Cores:", cores)
print(type(platform.machine()), type(cores))
