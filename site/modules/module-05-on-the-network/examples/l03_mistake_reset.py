found = []
for site in ["a.example", "bad site", "c.example"]:
    found = []
    if " " not in site:
        found.append(site)
print(found)
