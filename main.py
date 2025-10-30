import art
import random
logo = art.logo
print(logo)

def guess():
    guess = random.randint(1, 101)
    return guess

#Display a Welcome Message for Users
def display_message():
    print("Welcome to our Number Guessing Game.")
    print("Am thinking of a number between 1 and 100")

display_message()
def computer_value():
    value = random.randint(1,101)
    return value

guess_rounds = 0

#Difficulty level
def difficulty():
    difficulty_level = input("Choose a Difficulty. Hard or Easy").lower()
    if difficulty_level == 'hard':
        return guess_rounds + 5
    elif difficulty_level == 'easy':
        return guess_rounds + 10
    print(f"You have {guess_rounds} attempts remaining to guess the number")



guess_rounds = difficulty()

value = computer_value()
#Game logic
def play_game():
    global value
    global guess_rounds
    user_guess = int(input("Make a guess:"))
    if user_guess == value:
        print("You won.")
    print(f"You have {guess_rounds} guesses remaining")
    if user_guess != value and guess_rounds != 0:
        guess_rounds = guess_rounds - 1
        if user_guess > value :
            print("You guessed too high.")
            play_game()
        elif user_guess == value + 10:
            print("You are 5 Duo's from the Number")
            play_game()
        elif user_guess == value - 10:
            print("You are - 5 Duo's from the Number")
            play_game()
        elif user_guess < value:
            print("You guessed too low")
            play_game()
        elif user_guess > 100 or user_guess < 0:
            print("Computer's value is between 1 and 100")
    elif guess_rounds == 0:
        print(f"Game ended you failed to guess. \n The computer's guess was {value}")



play_game()




