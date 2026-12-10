free_gb = 120
try:
    movie_gb = float(input("Movie size in GB? "))
    movies = int(free_gb // movie_gb)
    print("Movies that fit:", movies)
except ZeroDivisionError:
    print("A movie can't be 0 GB.")
