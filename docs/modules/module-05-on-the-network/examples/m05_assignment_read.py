def summarize(sites, times):
    fastest = -1
    failed = []
    total = 0
    count = 0
    for i in range(len(sites)):
        if times[i] < 0:
            failed.append(sites[i])
        else:
            total += times[i]
            count += 1
            if fastest == -1 or times[i] < times[fastest]:
                fastest = i
    print("Fastest:", sites[fastest], times[fastest])
    print("Average:", total / count)
    print("Failed:", failed)


summarize(["a.ca", "b.com", "c.org", "d.net"], [42.0, -1, 18.5, 30.5])
