try:
    free_gb = float(input("Free space in GB? "))
    movie_gb = float(input("Movie size in GB? "))
    movies = int(free_gb // movie_gb)
    print(f"{movies} movies fit.")
except ValueError:
    print("Numbers only, please, like 120 or 4.7.")
except ZeroDivisionError:
    print("A movie can't be 0 GB. Try again with its real size.")
print("Thanks for using the movie counter.")
