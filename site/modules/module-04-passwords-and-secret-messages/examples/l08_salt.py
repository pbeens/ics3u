import hashlib


def hash_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


password = "tiger42"    # two people chose the same made-up password
print("Ana:", hash_text("x7Q" + password)[:16])
print("Ben:", hash_text("p2M" + password)[:16])
