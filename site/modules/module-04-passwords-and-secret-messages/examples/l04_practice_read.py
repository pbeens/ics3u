email = " Sam.Lee@School.ca "
clean = email.strip().lower()
print(clean)
print(clean.count("."))
print("@" in clean)
print(clean.replace("@", " at "))
