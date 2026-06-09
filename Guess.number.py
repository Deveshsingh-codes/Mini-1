import random

n = random.randint(1, 200)

print("I have selected a number between 1 and 200.")
print("You have only 9 attempts.")

number_of_guesses = 0
max_attempts = 9

while number_of_guesses < max_attempts:
    guess = int(input("Guess the number: "))
    number_of_guesses += 1

    if guess < n:
        print("Too small! Try again.")
    elif guess > n:
        print("Too large! Try again.")
    else:
        print(f"\n🎉 Congratulations! You guessed the number {n} in {number_of_guesses} attempts.")
        break

if number_of_guesses == max_attempts and guess != n:
    print("\n💀 Game Over!")
    print(f"The correct number was: {n}")