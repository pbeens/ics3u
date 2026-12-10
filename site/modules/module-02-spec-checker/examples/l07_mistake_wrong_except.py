try:
    movie_gb = float(input("Movie size in GB? "))
    print("Movies that fit:", int(120 // movie_gb))
except ZeroDivisionError:
    print("A movie can't be 0 GB.")
