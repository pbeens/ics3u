url = "https://www.example.ca/news/today.html"
start = url.find("//") + 2
end = url.find("/", start)
print(url[:start - 3])
print(url[start:end])
print(url[end:])
