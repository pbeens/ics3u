import time

start = time.perf_counter
for i in range(100):
    pass
end = time.perf_counter()
print(end - start)
