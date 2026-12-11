import hashlib

password = "tiger42"    # a made-up password
digest = hashlib.sha256(password.encode("utf-8")).hexdigest()
print(digest)
print(len(digest), "hex digits =", len(digest) * 4, "bits")
