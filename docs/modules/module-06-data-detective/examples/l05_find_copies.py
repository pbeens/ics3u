import hashlib

# Names from the sample folder; the contents are made up and tiny.
names = ["IMG_1534.png", "notes.txt", "Copy of IMG_1534.png", "IMG_8956.png"]
contents = [b"photo-1534", b"hello", b"photo-1534", b"photo-8956"]

seen = []
first = []
for i in range(len(names)):
    digest = hashlib.sha256(contents[i]).hexdigest()
    if digest in seen:
        where = seen.index(digest)
        print(names[i], "is a copy of", first[where])
    else:
        seen.append(digest)
        first.append(names[i])
print(len(seen), "different files")
