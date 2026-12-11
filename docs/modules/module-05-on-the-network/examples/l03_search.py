sites = ["school.example.ca", "games.example.com", "news.example.org"]
addresses = ["10.20.0.15", "203.0.113.50", "198.51.100.7"]
wanted = "news.example.org"
found = "not found"
for i in range(len(sites)):
    if sites[i] == wanted:
        found = addresses[i]
print(wanted, "is at", found)
