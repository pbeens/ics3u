# login_demo.py: sign up with a salted hash, then log in (Module 4, Lesson 8)
# Sample solution. Never type a real password.
import hashlib
import secrets

MAX_TRIES = 3


def hash_text(text):
    """
    Return the SHA-256 hash of text, as 64 hex digits.
    """
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


password = input("Sign up. Make up a password: ")
salt = secrets.token_hex(4)
stored = hash_text(salt + password)
password = ""    # the program forgets the password
print("Stored salt:", salt)
print("Stored hash:", stored)

tries = 0
logged_in = False
while tries < MAX_TRIES and not logged_in:
    attempt = input("Log in. Password: ")
    tries += 1
    if hash_text(salt + attempt) == stored:
        logged_in = True
    else:
        print("Wrong password.")
if logged_in:
    print("Welcome back!")
else:
    print("Account locked.")
