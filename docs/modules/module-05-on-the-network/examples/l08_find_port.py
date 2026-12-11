from urllib.parse import urlparse

for url in ["http://192.168.1.24:8000/", "https://example.ca/", "http://localhost/"]:
    p = urlparse(url)
    port = p.port
    if port is None:
        if p.scheme == "https":
            port = 443
        else:
            port = 80
    print(p.hostname, port)
