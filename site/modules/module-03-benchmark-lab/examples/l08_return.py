def mb_to_gb(mb):
    gb = mb / 1000
    return gb


phone = mb_to_gb(64000)
print(phone, "GB")
print(mb_to_gb(500) + mb_to_gb(1500), "GB")
