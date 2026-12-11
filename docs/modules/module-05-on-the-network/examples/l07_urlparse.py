from urllib.parse import urlparse

parts = urlparse("https://www.example.ca:8080/news/today.html?day=mon")
print(parts.scheme)
print(parts.hostname, parts.port)
print(parts.path)
print(parts.query)
