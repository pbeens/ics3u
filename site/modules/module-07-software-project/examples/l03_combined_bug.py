# The class project, combined. Two teams have finished; the class runs it.
def system_checks():
    return ["System", "Cores"], ["Windows", "8"], ["OK", "OK"]


def storage_checks():
    return ["Storage", "Free"], ["11 percent", "55 GB"], ["WARN"]


labels = []
ratings = []
for team in [system_checks, storage_checks]:
    more_labels, more_values, more_ratings = team()
    labels += more_labels
    ratings += more_ratings

print(len(labels), len(ratings))
for i in range(len(labels)):
    print(labels[i], ratings[i])
