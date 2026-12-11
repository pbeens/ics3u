import hashlib

a = hashlib.sha256(b"cat").hexdigest()
b = hashlib.sha256(b"cat").hexdigest()
c = hashlib.sha256(b"cat ").hexdigest()
print(a == b, a == c, len(a))
