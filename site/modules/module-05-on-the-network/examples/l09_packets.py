message = "MEET AT NOON"
SIZE = 4
packets = []
for i in range(0, len(message), SIZE):
    packets.append(message[i:i + SIZE])
print(packets)
print(len(packets), "packets")
