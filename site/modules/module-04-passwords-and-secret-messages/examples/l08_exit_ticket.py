import hashlib

a = hashlib.sha256("cat".encode("utf-8")).hexdigest()
b = hashlib.sha256("cat".encode("utf-8")).hexdigest()
print(a == b)
print(len(a))
