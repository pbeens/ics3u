url = "https://login.example.ca.evil.net/"
start = url.find("//") + 2
end = url.find("/", start)
print(url[start:end])
print(url[start:end].endswith("example.ca"))
