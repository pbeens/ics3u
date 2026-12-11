url = "https://example.ca"
start = url.find("//") + 2
end = url.find("/", start)
print("Site:", url[start:end])
