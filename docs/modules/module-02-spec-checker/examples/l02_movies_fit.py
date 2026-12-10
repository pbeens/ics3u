free_gb = 126
movie_gb = 4
movies = free_gb // movie_gb
spare_gb = free_gb % movie_gb
print("Movies that fit:", movies)
print("GB left over:", spare_gb)
print("Check:", movies * movie_gb + spare_gb)
