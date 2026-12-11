import hashlib

STORED = hashlib.sha256("tiger42".encode("utf-8")).hexdigest()

attempt = "tiger42"
if attempt == STORED:
    print("Welcome back!")
else:
    print("Wrong password.")
