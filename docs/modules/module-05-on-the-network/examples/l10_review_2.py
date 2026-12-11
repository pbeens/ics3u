found = []
for site in ["a.ca", "b.com", "c.ca"]:
    if ".ca" in site:
        found.append(site[0])
print(found)
