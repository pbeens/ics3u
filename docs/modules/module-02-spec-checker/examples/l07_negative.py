try:
    movie_gb = float(input("Movie size in GB? "))
    if movie_gb <= 0:
        print("A movie's size must be more than 0 GB.")
    else:
        print(f"Ten movies: {movie_gb * 10:.1f} GB")
except ValueError:
    print("Numbers only, please.")
