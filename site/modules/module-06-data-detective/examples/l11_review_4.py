import hashlib

contents = [b"x", b"y", b"x", b"x", b"y"]
seen = []
copies = 0
for data in contents:
    digest = hashlib.sha256(data).hexdigest()
    if digest in seen:
        copies += 1
    else:
        seen.append(digest)
print(copies, len(seen))
