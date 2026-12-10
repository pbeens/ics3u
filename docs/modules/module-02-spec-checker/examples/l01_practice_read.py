import os

cores = os.cpu_count()
threads_each = 2
print("Cores:", cores)
print("Threads:", cores * threads_each)
print("Cores as text:", str(cores) + "!")
print(type(cores) == type(threads_each))
