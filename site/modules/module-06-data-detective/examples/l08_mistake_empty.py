years = [2014, 2021, 2016]
broken_years = []
for year in years:
    if year < 2010:
        broken_years.append(year)

total = 0
for year in broken_years:
    total += 2026 - year
print("Average age of the oldest:", total / len(broken_years))
