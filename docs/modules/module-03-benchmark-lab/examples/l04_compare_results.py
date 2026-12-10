classroom = 0.021
browser = 0.084
colab = 0.035
print(f"Browser: {browser / classroom:.1f} times as long as the classroom")
print(f"Colab:   {colab / classroom:.1f} times as long as the classroom")
print("Fastest:", min(classroom, browser, colab), "s")
