import random
def number_guess():
   tries = 7
   secret_number = random.randint(1,50)
   for i in range(7):
      guess = int(input("What is your guess?: "))
      if guess == secret_number:
         print("You have guessed correctly!")
         print(f'You had ' , {tries}, ' tries left')
         break
      if guess != secret_number:
         print("You guessed incorrectly")
         tries -= 1
      if tries == 0:
         print("You are out of tries")
         break
      if secret_number in range(10,20) and guess in range(30,40):
         print("You should probably go lower")
      if secret_number in range(30,40) and guess in range(10,20):
         print("You should probably go higher")
      if secret_number in range(40,50) and guess in range(10,20):
         print("You should definitely go higher")
      if secret_number in range(1,10) and guess in range(10,20):
         print("You should go a bit higher")
      if secret_number in range(10,20) and guess in range(1,10):
         print("You should go a bit lower")
      if secret_number in range(10,20) and guess in range(40,50):
         print("You gotta go way lower man")
number_guess()