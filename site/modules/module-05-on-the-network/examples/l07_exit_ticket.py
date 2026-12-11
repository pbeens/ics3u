from urllib.parse import urlparse

p = urlparse("http://games.example.com/top/list.html")
print(p.scheme == "https", p.hostname)
print(p.path.split("/")[-1])
