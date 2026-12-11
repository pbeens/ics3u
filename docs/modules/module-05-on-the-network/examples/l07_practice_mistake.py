from urllib.parse import urlparse

parts = urlparse("https://example.ca/a/b.html")
print(parts.hostname)
print(parts.path.split("/")[3])
