# Uses the functions in l06_password_tools.py, which must be in the same folder.
import l06_password_tools as tools

password = input("Make up a password to test: ")
points = tools.score(password)
print("Score:", points, "out of 5")
if not tools.has_digit(password):
    print("Tip: add a digit.")
if len(password) < 12:
    print("Tip: longer is stronger. Try three or four random words.")
