sites = ["a.ca", "bb.com", "ccc.org", "dd.ca"]
canadian = []
for site in sites:
    if site.endswith(".ca"):
        canadian.append(site)
print(canadian)
print(len(canadian), len(sites))
