def score(password):
    points = 0
    if len(password) >= 8:
        points += 1
    if password.lower() != password:
        points += 1
    return points


print(score("tiger"), score("Tigerlily"))
