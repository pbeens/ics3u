# lab_health_check.py: the class project, complete (teacher reference, Module 7, Part 1)
# Team:
# Date:
#
# How it works: each team writes ONE function that returns three parallel lists:
#   labels   the name of each check, such as "Cores"
#   values   what was found, as text, such as "8"
#   ratings  "OK", "WARN", or "FAIL" for each check
# The three lists must always be the same length.
# main() calls every team's function and prints one report.
#
# Replace only YOUR team's function. Do not change main() or rate().

import os
import platform
import shutil
import socket
import time


def rate(value, warn, fail):
    """
    Return "OK", "WARN", or "FAIL" for a value where bigger is worse.
    value >= fail is "FAIL", value >= warn is "WARN", otherwise "OK".
    """
    if value >= fail:
        return "FAIL"
    if value >= warn:
        return "WARN"
    return "OK"


def system_checks():
    """
    TEAM SYSTEM (Modules 1 and 2): operating system and number of cores.
    """
    cores = os.cpu_count()
    if cores is None:
        return (["System", "Cores"], [platform.system(), "unknown"], ["OK", "WARN"])
    cores_rating = "OK" if cores >= 2 else "WARN"
    return (["System", "Cores"], [platform.system(), str(cores)], ["OK", cores_rating])


def speed_checks():
    """
    TEAM SPEED (Module 3): time one million additions.
    """
    start = time.perf_counter()
    total = 0
    for i in range(1000000):
        total += i
    seconds = time.perf_counter() - start
    return ["Speed"], [f"{seconds:.2f} seconds"], [rate(seconds, 0.5, 2.0)]


def network_checks():
    """
    TEAM NETWORK (Module 5): look up a web address and time it.
    Never crash if the network is down: rate it "FAIL" instead.
    """
    socket.setdefaulttimeout(3)
    start = time.perf_counter()
    try:
        socket.gethostbyname("python.org")
    except OSError:
        return ["Network"], ["lookup failed"], ["FAIL"]
    milliseconds = (time.perf_counter() - start) * 1000
    return ["Network"], [f"{milliseconds:.0f} ms lookup"], [rate(milliseconds, 200, 1000)]


def storage_checks():
    """
    TEAM STORAGE (Module 6): how much of the drive is used?
    WARN at 80 percent used or more, FAIL at 90 percent or more.
    """
    try:
        total, used, free = shutil.disk_usage(os.path.expanduser("~"))
    except OSError:
        return ["Storage"], ["could not read the drive"], ["FAIL"]
    percent_used = used / total * 100
    return ["Storage"], [f"{100 - percent_used:.0f} percent free"], [rate(percent_used, 80, 90)]


def main():
    """
    Run every team's checks and print the report.
    """
    labels = []
    values = []
    ratings = []
    for team in [system_checks, speed_checks, network_checks, storage_checks]:
        more_labels, more_values, more_ratings = team()
        labels += more_labels
        values += more_values
        ratings += more_ratings

    print("Lab Health Check")
    print("-" * 40)
    for i in range(len(labels)):
        print(f"{labels[i]:<12} {values[i]:<18} {ratings[i]}")
    print("-" * 40)
    print("Problems:", ratings.count("FAIL"), " Warnings:", ratings.count("WARN"))


main()
