import secrets

WORDS = ["apple", "river", "candle", "orbit", "maple", "tiger", "violin",
         "ladder", "comet", "garden", "pencil", "harbour", "lemon", "rocket",
         "canyon", "button"]

phrase = ""
for i in range(4):
    phrase = phrase + secrets.choice(WORDS) + "-"
print(phrase[:-1])
print("Possible phrases:", len(WORDS) ** 4)
