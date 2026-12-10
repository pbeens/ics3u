answer = " No".strip().lower()
need_gb = 8
have_gb = 6
print(answer)
if have_gb >= need_gb and answer == "no":
    print("PASS")
else:
    print("FAIL")
