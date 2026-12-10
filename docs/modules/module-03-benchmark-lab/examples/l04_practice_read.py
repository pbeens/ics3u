laptop = [0.031, 0.029, 0.030]
phone = [0.062, 0.058, 0.060]
laptop_avg = sum(laptop) / len(laptop)
phone_avg = sum(phone) / len(phone)
print(f"Laptop: {laptop_avg:.3f} s")
print(f"Phone:  {phone_avg:.3f} s")
print(f"The laptop is {phone_avg / laptop_avg:.1f} times as fast")
