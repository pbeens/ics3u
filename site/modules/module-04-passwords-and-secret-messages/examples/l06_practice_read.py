def feedback(points):
    if points <= 1:
        return "Weak"
    elif points <= 3:
        return "OK"
    return "Strong"


for p in [0, 2, 3, 5]:
    print(p, feedback(p))
