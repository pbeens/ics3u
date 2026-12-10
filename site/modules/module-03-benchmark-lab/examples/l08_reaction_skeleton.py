# Reaction timer skeleton: fill in each TODO, then delete the TODO comment.
import random
import time


def wait_random():
    """
    Wait between 2 and 5 seconds.
    """
    # TODO: sleep for a random time between 2 and 5 seconds
    pass


def one_round():
    """
    Run one round and return the reaction time in seconds.
    """
    input("Press Enter, then wait for GO!")
    wait_random()
    start = time.perf_counter()
    input("GO!")
    # TODO: return the number of seconds since start
    return 0


# TODO: run three rounds with a loop and print the best time in milliseconds
print(one_round())
