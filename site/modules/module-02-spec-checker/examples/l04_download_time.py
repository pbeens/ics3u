# Input
size_mb = float(input("Download size in MB? "))
speed_mbps = float(input("Internet speed in Mbps? "))

# Process
seconds = size_mb * 8 / speed_mbps
minutes = seconds / 60

# Output
print(f"About {seconds:.0f} seconds ({minutes:.1f} minutes)")
