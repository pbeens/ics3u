cores = int(input("Cores? "))
ram_gb = int(input("RAM in GB? "))
if cores >= 8 and ram_gb >= 16:
    print("Good for video editing and gaming")
elif cores >= 4 or ram_gb >= 8:
    print("Fine for school work and browsing")
else:
    print("Basic tasks only")
