# Runs on your own computer only: the browser can't open network connections.
import socket
import time

for site in ["example.com", "no-such-site.invalid", "10.255.255.1"]:
    try:
        start = time.perf_counter()
        connection = socket.create_connection((site, 443), timeout=2)
        connection.close()
        print(f"{site}: {(time.perf_counter() - start) * 1000:.1f} ms")
    except socket.gaierror:
        print(f"{site}: no such site. Check the spelling.")
    except TimeoutError:
        print(f"{site}: no answer. The site or your connection may be down.")
    except OSError:
        print(f"{site}: couldn't connect. Are you online?")
