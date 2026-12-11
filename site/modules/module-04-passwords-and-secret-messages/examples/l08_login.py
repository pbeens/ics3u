import hashlib

# The website stored this when the account was made: the hash, not the password.
STORED = "a93f3f9cb9e641d7c4be578d2ab043f5a585323cc9aa78649119748dd58cb327"


def hash_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


attempt = input("Password: ")
if hash_text(attempt) == STORED:
    print("Welcome back!")
else:
    print("Wrong password.")
