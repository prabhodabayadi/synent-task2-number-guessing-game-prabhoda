import random

def get_valid_guess() -> int:
    
    while True:
        try:
            user_input = input("Enter your guess (1-100): ").strip()
            guess = int(user_input)
            
            if 1 <= guess <= 100:
                return guess
            else:
                print(" enter a number between 1 and 100.")
        except ValueError:
            print(" Invalid input")

def play_game():
    
    print("\n" + "="*40)
    print(" WELCOME TO THE NUMBER GUESSING GAME ")
    print("="*40)
    print("I have chosen a random number between 1 and 100.")
    print("Can you guess what it is?\n")

   
    secret_number = random.randint(1, 100)
    attempts = 0

   
    while True:
        guess = get_valid_guess()
        attempts += 1

        if guess < secret_number:
            print(" Too low! Try a higher number.")
        elif guess > secret_number:
            print(" Too high! Try a lower number.")
        else:
            # Correct guess breaks the loop and ends the game
            print(f"\n CONGRATULATIONS! You got it right!")
            print(f"It took you {attempts} attempts to guess the number {secret_number}.\n")
            break

if __name__ == "__main__":
  
    play_game()