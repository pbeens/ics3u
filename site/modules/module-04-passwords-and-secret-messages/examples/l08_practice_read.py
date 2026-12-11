import hashlib

for word in ["a", "ab", "a much longer piece of text"]:
    digest = hashlib.sha256(word.encode("utf-8")).hexdigest()
    print(len(word), len(digest))
