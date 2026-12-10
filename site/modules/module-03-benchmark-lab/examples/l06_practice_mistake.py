import time

wait = input("Seconds to wait? ")
print("Waiting...")
finish = time.perf_counter() + wait
while time.perf_counter() < finish:
    pass
print("Done")
