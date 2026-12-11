import hashlib

for password in ["tiger42", "tiger43", "Tiger42"]:
    digest = hashlib.sha256(password.encode("utf-8")).hexdigest()
    print(password, digest[:16])
