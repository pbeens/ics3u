import hashlib

for text in ["report", "report", "Report"]:
    digest = hashlib.sha256(text.encode()).hexdigest()
    print(text, digest[:12])
