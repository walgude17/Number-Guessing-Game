import random 

print("======================================================")
print("WELCOME TO NUMBER GUESSING GAME")
print("======================================================")

secret_number = random.randint(1,100)

guess = int(input("Enter your number:"))
attempts = 1

while guess != secret_number:

  if guess > secret_number:
    print("TOO HIGH !!!")
  else:
    print("TOO LOW !!!")  

  guess = int(input("Try Again:"))
  attempts += 1

print("Congratulations !!! You guessed the number.")
print("You guessed the number in ",attempts,"attempts")