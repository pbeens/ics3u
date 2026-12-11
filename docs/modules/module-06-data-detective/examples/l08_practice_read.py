years = [2015, 2022, 2019]
THIS_YEAR = 2026

youngest = 0
for i in range(len(years)):
    if years[i] > years[youngest]:
        youngest = i
print("Newest:", years[youngest], "age", THIS_YEAR - years[youngest])
print("Oldest age:", THIS_YEAR - min(years))
