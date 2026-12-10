free_gb = float(input("Free space in GB? "))
movie_gb = float(input("Size of one movie in GB? "))
movies = int(free_gb // movie_gb)
spare_gb = free_gb % movie_gb
print(f"{movies} movies fit, with {spare_gb:.1f} GB to spare.")
