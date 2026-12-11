# Runs on your own computer only: the browser can't look up real addresses.
import socket

sites = ["example.com", "wikipedia.org", "python.org"]
addresses = []
for site in sites:
    addresses.append(socket.gethostbyname(site))
for i in range(len(sites)):
    print(f"{sites[i]:<16}{addresses[i]}")
