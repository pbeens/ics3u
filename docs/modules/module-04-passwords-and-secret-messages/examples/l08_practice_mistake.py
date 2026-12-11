import hashlib

digest = hashlib.sha256("tiger42".encode("utf-8"))
print("Digest:", digest[:16])
