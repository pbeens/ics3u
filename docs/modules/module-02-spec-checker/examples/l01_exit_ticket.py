import os

cores = 4
print("Cores: " + str(cores))
print(f"Half the cores: {cores / 2}")
print(type(os.cpu_count()))
