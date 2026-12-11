expected = [0, 1, 2, 3, 4]
arrived = [0, 1, 3, 4]
missing = []
for n in expected:
    if n not in arrived:
        missing.append(n)
print("Resend:", missing)
