import random
from fractions import Fraction
# max_rolls defines the maximum number of times the user can play the game
MAX_ROLLS = 10

# roll_die is simulating rolling a die, random int between 1 and 6
def roll_die():
    return random.randint(1, 6)
# parse_answer is taking the users answer and converting it into a fraction if valid
def parse_answer(text):
    try:
        return Fraction(text.strip())
    except (ValueError, ZeroDivisionError):
        return None

# checks whether the answer is correct within a 0.01 tolerance to account for rounding errors
def is_correct(answer, correct, tolerance=0.01):

    return abs(float(answer) - float(correct)) <= tolerance * float(correct)

# introduces user to game and takes the input for their bet amount, keeps asking until receives a valid number
def get_bet():
    while True:
        try:
            bet = float(input("Welcome to dice roll, enter your bet amount to try and win big: £"))
            if bet > 0:
                return bet
            print("Bet must be more than 0.")
        except ValueError:
            print("Please enter a valid number.")

# play is the game function:
def play():
    pot = get_bet()
    # stores the running pot total
    rolls = []
    # creates a list of the die rolls to be referred to later

    for n in range(1, MAX_ROLLS + 1):
    # defines the turns using MAX_ROLLS
        if n == 1:
            input("Press Enter to roll the die and start the game...")
        else:
            input("Press Enter to roll the die and keep playing and double your money...")
        roll = roll_die()
        rolls.append(roll)
        # Stores the roll in the rolls list
        print(f"You rolled a {roll}!")

        if n == 1:
            sequence = str(rolls[0])
            # accounting for different text if not the first roll
        else:
            sequence = (", then a ").join(str(r) for r in rolls)
        if n ==1:
            print(f"\nQuestion {n}: What is the probability of rolling a {sequence} first?")
        else:
            print(f"\nQuestion {n}: What is the probability of rolling a {sequence}, in that order?")
        correct = Fraction(1, 6) ** n
        # correct answer will always be 1 over 6 to the power n
        answer = parse_answer(input("Your answer (answer in fractions or decimals): "))

        if answer is not None and is_correct(answer, correct):
            pot *=2
            print(f"Correct! You now have £{pot:.2f}")
        #   doubles pot value and tells user correct, prints pot value
        else:
            print(f"Not quite. The answer was {correct} (≈ {float(correct):.6f}).")
            print(f"Game over! You got {n - 1} right and you lose everything.")
            return
    #       if not correct, tells user right answer, ends game and they lose
    print(f"You answered all {MAX_ROLLS} questions correctly and win £{pot:.2f}!")

play()






