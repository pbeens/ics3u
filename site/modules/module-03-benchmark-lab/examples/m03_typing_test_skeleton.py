# Typing Speed Test (Module 3 Assignment)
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
# Don't change the two functions marked DONE.

import random
import time

SENTENCES = [
    "the quick brown fox jumps over the lazy dog",
    "a benchmark is a loop with a stopwatch around it",
    "python runs one line at a time on one core",
    "every byte on the drive is eight bits",
    "the browser lends python a single core",
]
ROUNDS = 3


def accuracy(target, typed):
    """
    DONE. Return the percentage of characters typed correctly.
    """
    correct = 0
    for i in range(len(target)):
        if i < len(typed) and typed[i] == target[i]:
            correct += 1
    return correct / len(target) * 100


def count_words(text):
    """
    DONE. Return the number of words in text.
    """
    return len(text.split())


def words_per_minute(words, seconds):
    """
    TODO: Return the words per minute.
    If seconds is less than 1, return 0: nobody types a sentence that
    fast, so the timer must have gone wrong.
    """
    return 0


def one_round(round_number):
    """
    TODO: Run one round, then return the words per minute.
    1. Choose a random sentence from SENTENCES and show it.
    2. Time how long the user takes to type it.
    3. Work out the words per minute and the accuracy.
    4. Print both, rounded sensibly.
    """
    return 0


# ===== Main program =====
# TODO: Run ROUNDS rounds with a loop. Keep track of the best words per
# minute, and print it at the end.
print("=== Typing Speed Test ===")
one_round(1)

# ===== Part C: Flow chart =====
# Draw your flow chart before you write Part B (on paper or in a drawing
# tool), and hand it in with this file.
#
# ===== Part D: Benchmark report =====
# Hand in your benchmark report as a separate document (see the
# assignment page).
