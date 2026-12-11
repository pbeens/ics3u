from urllib.parse import urlparse

p = urlparse("https://shop.example.ca:8443/cart")
print(p.hostname, p.port, p.path)
