import hashlib

contents = [b"abc", b"abd", b"abc", b"abc"]
digests = []
copies = 0
for data in contents:
    digest = hashlib.sha256(data).hexdigest()
    if digest in digests:
        copies += 1
    else:
        digests.append(digest)
print(len(digests), "different,", copies, "copies")
