octets = []
for part in "10.0.42.7".split("."):
    octets.append(int(part))
print(octets)
print(octets[2] * 2, len(octets))
