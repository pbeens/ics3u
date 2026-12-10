import random

random.seed(2)
wins = 0
games = 20
for game in range(games):
    if random.random() < 0.25:
        wins += 1
print(f"Won {wins} of {games} ({wins / games * 100:.0f}%)")
