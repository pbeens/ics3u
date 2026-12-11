import hashlib

text = "report"
digest = hashlib.sha256(text).hexdigest()
print(digest[:12])
