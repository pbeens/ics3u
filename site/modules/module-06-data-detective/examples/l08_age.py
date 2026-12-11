devices = ["Desktop", "Laptop", "Desktop", "Monitor", "Laptop"]
years = [2014, 2021, 2016, 2013, 2023]
THIS_YEAR = 2026

total_age = 0
oldest = 0
for i in range(len(years)):
    age = THIS_YEAR - years[i]
    total_age += age
    if age > THIS_YEAR - years[oldest]:
        oldest = i
print("Average age:", total_age / len(years), "years")
print("Oldest:", devices[oldest], THIS_YEAR - years[oldest], "years")
