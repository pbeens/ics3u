width_px = 1920
height_px = 1080
diagonal_in = 24

diagonal_px = (width_px ** 2 + height_px ** 2) ** 0.5
ppi = diagonal_px / diagonal_in

print(f"Diagonal: {diagonal_px:.0f} pixels")
print(f"Sharpness: {ppi:.0f} pixels per inch")
