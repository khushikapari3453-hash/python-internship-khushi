import random

secret_num=random.randint(1,20)

attempts=5

print("Welcome to Number Guessing Game!")
print("Guess a number between 1 and 20")

for i in range(1,attempts+1):#5+1=6
    guess=int(input("enter your number:"))

    if (guess==secret_num):
        print("Congratulations! You Win!")
        break

    elif(guess>secret_num):
        print("to high!")

    else:
        print("to low!")

else:
    print("game over!")
    print(F"the correct number was:{guess}")