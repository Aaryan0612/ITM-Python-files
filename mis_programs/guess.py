secret_num = 5

for attempt in range(1, 6):
    guess = int(input("Guess the secret number (between 1 and 10): "))
    
    if guess == secret_num:
        print(f"Congratulations! You've guessed the correct number in {attempt} attempts.")

        break
    elif guess < secret_num:
        print("Too low. Try again.")
        continue
    else:
        print("Too high. Try again.")
else:
    print("Bad luck try again, well the secret number was", secret_num)