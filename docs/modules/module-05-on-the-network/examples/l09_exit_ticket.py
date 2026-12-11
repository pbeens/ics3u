data = "ABCDEFG"
packets = []
for i in range(0, len(data), 3):
    packets.append(data[i:i + 3])
print(packets, len(packets))
