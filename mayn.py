import random


number = random.randint(1, 20)
lives = 5
score = 100

while lives > 0:
    guess = int(input("1-20  "))
    if guess == number:
        print(f"congrates!  the number is {number}. the score is {score}")
        break
    else:
        lives -= 1
        score -= 10
        hint = "less" if guess > number else "more"
        print(f"wrong, try {hint}. lives: {lives}, score: {score}")

if lives == 0:
    print(f"Done: {number}")