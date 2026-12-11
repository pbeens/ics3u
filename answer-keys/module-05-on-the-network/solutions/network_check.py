# network_check.py: Is it me or the Wi-Fi? (Module 5 Assignment)
# Name: Sample solution (teacher)
# Date: 2026-12-10
#
# ===== Part A: Read =====
# Answer the Part A questions here, in comments.
# 1.
# 2.
# 3.
# 4.
# 5.
# 6.
#
# ===== Part B: Write =====
# Runs on your own computer only: the browser can't use the network.

import csv
import datetime
import ipaddress
import socket
import time

SITES = ["example.com", "wikipedia.org", "python.org", "no-such-site.invalid"]
PORT = 443
TIMEOUT = 3
LOG_FILE = "network_log.csv"


def my_name_and_address():
    """
    Return this computer's host name and local IP address.
    """
    name = socket.gethostname()
    try:
        probe = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        probe.connect(("8.8.8.8", 80))    # sends nothing; picks a route
        address = probe.getsockname()[0]
        probe.close()
    except OSError:
        address = "127.0.0.1"
    return name, address


def is_private(address):
    """
    Return True if address (text such as "192.168.1.24") is a
    private address. Use the ipaddress module.
    """
    return ipaddress.ip_address(address).is_private


def time_site(site):
    """
    Return how many milliseconds it takes to connect to site on PORT,
    or -1 if it fails. Never crash: catch socket.gaierror (no such site),
    TimeoutError (no answer), and OSError (anything else), and print a
    plain-language message and a suggestion for each.
    """
    try:
        start = time.perf_counter()
        connection = socket.create_connection((site, PORT), timeout=TIMEOUT)
        connection.close()
        return round((time.perf_counter() - start) * 1000, 1)
    except socket.gaierror:
        print(f"  {site}: no such site. Check the spelling, or your DNS.")
    except TimeoutError:
        print(f"  {site}: no answer in {TIMEOUT} s. The site may be down, or your connection is slow.")
    except OSError:
        print(f"  {site}: couldn't connect. Check that you're online.")
    return -1


def summarize(sites, times):
    """
    Print the fastest and slowest sites with their times, the average
    time, and a list of the sites that failed (time -1). Find the fastest
    and slowest with your own loop, not min() or max(). If every site
    failed, say so instead of crashing.
    """
    fastest = -1
    slowest = -1
    total = 0
    count = 0
    failed = []
    for i in range(len(sites)):
        if times[i] < 0:
            failed.append(sites[i])
        else:
            total += times[i]
            count += 1
            if fastest == -1 or times[i] < times[fastest]:
                fastest = i
            if slowest == -1 or times[i] > times[slowest]:
                slowest = i
    if count == 0:
        print("Every site failed. It's probably your connection, not the sites.")
    else:
        print(f"Fastest: {sites[fastest]} ({times[fastest]} ms)")
        print(f"Slowest: {sites[slowest]} ({times[slowest]} ms)")
        print(f"Average: {total / count:.1f} ms")
    print("Failed:", failed)


def log_run(sites, times):
    """
    Add one row per site to LOG_FILE: the date and time
    ("2026-12-14 09:05"), the site, and its time. Use append mode, so
    every run is kept.
    """
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(LOG_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        for i in range(len(sites)):
            writer.writerow([stamp, sites[i], times[i]])


print("=== Is It Me or the Wi-Fi? ===")
name, address = my_name_and_address()
print("This computer:", name, "at", address)
if is_private(address):
    print("That's a private address: it only works inside your home or school network.")
else:
    print("That's a public address: the whole internet can see it.")

times = []
for site in SITES:
    ms = time_site(site)
    times.append(ms)
    if ms >= 0:
        print(f"  {site}: {ms} ms")

summarize(SITES, times)
log_run(SITES, times)
print("Saved to", LOG_FILE)
