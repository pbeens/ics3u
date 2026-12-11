# Ten rows from a made-up school device list.
devices = ["Desktop", "Laptop", "Desktop", "Monitor", "Laptop",
           "Projector", "Desktop", "Printer", "Monitor", "Laptop"]
years = [2014, 2021, 2016, 2013, 2023, 2015, 2019, 2012, 2018, 2024]
conditions = ["broken", "works", "repairable", "broken", "works",
              "repairable", "works", "broken", "works", "works"]

kinds = []
counts = []
for condition in conditions:
    if condition not in kinds:
        kinds.append(condition)
        counts.append(0)
    counts[kinds.index(condition)] += 1

for i in range(len(kinds)):
    percent = counts[i] / len(conditions) * 100
    print(kinds[i], counts[i], str(round(percent)) + "%")
