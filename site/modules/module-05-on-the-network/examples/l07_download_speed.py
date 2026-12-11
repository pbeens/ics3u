# Runs on your own computer only: the browser can't download pages this way.
import time
import urllib.request

URL = "https://www.python.org/"
start = time.perf_counter()
with urllib.request.urlopen(URL, timeout=10) as response:
    data = response.read()
seconds = time.perf_counter() - start
megabits = len(data) * 8 / 1_000_000
print(f"Downloaded {len(data):,} bytes in {seconds:.2f} s")
print(f"Speed: {megabits / seconds:.1f} Mbps")
