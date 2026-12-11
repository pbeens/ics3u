# Runs on your own computer only: the browser can't open network connections.
import socket
import time

sites = ["example.com", "wikipedia.org", "python.org"]
times = []
for site in sites:
    start = time.perf_counter()
    connection = socket.create_connection((site, 443), timeout=3)
    connection.close()
    ms = (time.perf_counter() - start) * 1000
    times.append(ms)
    print(f"{site:<16}{ms:6.1f} ms")
print(f"Average: {sum(times) / len(times):.1f} ms")
