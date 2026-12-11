# network_check.py: Is it me or the Wi-Fi? (Module 5 Assignment)
# Name:
# Date:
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
# Complete every TODO, then delete the word TODO.
# Don't change the functions marked DONE.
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
    DONE. Return this computer's host name and local IP address.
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
    TODO: Return True if address (text such as "192.168.1.24") is a
    private address. Use the ipaddress module.
    """
    return False


def time_site(site):
    """
    TODO: Return how many milliseconds it takes to connect to site on PORT,
    or -1 if it fails. Never crash: catch socket.gaierror (no such site),
    TimeoutError (no answer), and OSError (anything else), and print a
    plain-language message and a suggestion for each.
    """
    return -1


def summarize(sites, times):
    """
    TODO: Print the fastest and slowest sites with their times, the average
    time, and a list of the sites that failed (time -1). Find the fastest
    and slowest with your own loop, not min() or max(). If every site
    failed, say so instead of crashing.
    """
    print("Summary not written yet.")


def log_run(sites, times):
    """
    TODO: Add one row per site to LOG_FILE: the date and time
    ("2026-12-14 09:05"), the site, and its time. Use append mode, so
    every run is kept.
    """


print("=== Is It Me or the Wi-Fi? ===")
name, address = my_name_and_address()
print("This computer:", name, "at", address)
# TODO: say whether the address is private, using is_private().

times = []
# TODO: time every site in SITES with time_site(), and append each result
# to times.

summarize(SITES, times)
log_run(SITES, times)
print("Saved to", LOG_FILE)
