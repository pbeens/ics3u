for size_gb in [1, 5, 10]:
    for speed in [10, 100]:
        seconds = size_gb * 8000 / speed
        print(f"{size_gb} GB at {speed} Mbps: {seconds:.0f} s")
