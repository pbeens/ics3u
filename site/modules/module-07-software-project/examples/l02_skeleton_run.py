# lab_health_check.py: the class project skeleton (Module 7, Part 1)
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
    TEAM SYSTEM (Modules 1 and 2): return labels, values, ratings for the
    operating system and the number of cores.
    """
    return ["System"], ["not written yet"], ["WARN"]


def speed_checks():
    """
    TEAM SPEED (Module 3): time a simple job and rate how long it took.
    """
    return ["Speed"], ["not written yet"], ["WARN"]


def network_checks():
    """
    TEAM NETWORK (Module 5): look up a web address and time it.
    Never crash if the network is down: rate it "FAIL" instead.
    """
    return ["Network"], ["not written yet"], ["WARN"]


def storage_checks():
    """
    TEAM STORAGE (Module 6): how much of the drive is free?
    """
    return ["Storage"], ["not written yet"], ["WARN"]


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
