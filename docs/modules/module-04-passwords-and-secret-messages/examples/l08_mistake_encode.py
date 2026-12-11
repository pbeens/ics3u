import hashlib

password = "tiger42"
print("Hashing...")
digest = hashlib.sha256(password).hexdigest()
print(digest)
