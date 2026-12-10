photo_mb = 3
card_gb = 64
card_mb = card_gb * 1000
photos = card_mb // photo_mb
print("Photos:", photos)
print("MB left:", card_mb % photo_mb)
print("Full cards for 50000 photos:", 50000 * photo_mb // card_mb)
