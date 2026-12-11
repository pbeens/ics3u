# Runs on your own computer only: times real connections and adds them to a log.
import csv
import datetime
import socket
import time

sites = ["example.com", "python.org"]
stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
with open("network_log.csv", "a", newline="") as file:
    writer = csv.writer(file)
    for site in sites:
        try:
            start = time.perf_counter()
            socket.create_connection((site, 443), timeout=3).close()
            ms = round((time.perf_counter() - start) * 1000, 1)
        except OSError:
            ms = -1
        writer.writerow([stamp, site, ms])
        print(stamp, site, ms)
