import math

ppi_a = math.sqrt(1920 ** 2 + 1080 ** 2) / 24
ppi_b = math.sqrt(2560 ** 2 + 1440 ** 2) / 27
print(f"Monitor A (24 in, 1920 x 1080): {ppi_a:.0f} ppi")
print(f"Monitor B (27 in, 2560 x 1440): {ppi_b:.0f} ppi")
if ppi_b > ppi_a:
    print(f"B is sharper by {ppi_b - ppi_a:.0f} ppi")
else:
    print(f"A is sharper by {ppi_a - ppi_b:.0f} ppi")
