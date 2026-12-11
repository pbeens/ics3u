from urllib.parse import urlparse

p = urlparse("http://10.0.0.7:5000/hello")
print(p.hostname, p.port, p.path)
