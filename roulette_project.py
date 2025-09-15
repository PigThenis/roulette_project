# Roulette Wheel #
from random import choice
from time import sleep

pockets = [str(n) for n in range(37)]
groups = ["Red", "Black", "Low", "High", "Even", "Odd"]
reds = [1, 3, 5, 7, 9, 12, 14, 16, 19, 21, 23, 25, 27, 30, 32, 34, 36]

def main():
    print("Welcome to roulette!\n")
    sleep(0.5)
    balance = deposit()
    print(f"Your balance is now ${balance}")
    while balance > 0:
        amount, pocket, bet_type = place_bet(balance)
        decision = input("Are you ready to roll? (y/n) or (q to quit)\n>")
        if decision == 'y':
            if pocket in roulette_spin():
                print("You win!")
                if bet_type == "inside":
                    balance += amount * 35
                else:
                    balance += amount
            else:
                print("You lose!")
                balance -= amount
            print(f"Your balance is now ${balance}")
        elif decision == 'n' or 'q':
            break
    print("Game over!")


def deposit():
    while True:
        amount = input("How much would you like to deposit? \n$ ")
        if amount.isdigit():
            amount = int(amount)
            if amount > 0:
                break
            else:
                print("Sorry, you must enter a number greater than 0.")
        else:
            print("Sorry, you must enter a valid number")

    return amount

def roulette_spin():
    print("Rolling..." )
    sleep(2)
    number = choice(pockets)
    N = int(number)
    color = "" if N < 1 else "Red" if N in reds else "Black"
    oddEven = "" if N < 1 else "Even" if N%2 == 0 else "Odd"
    lowHigh = "" if N < 1 else "Low" if N <= 18 else "High"
    print(number, color)
    return number, color, oddEven, lowHigh

def place_bet(balance):
    while True:
        raw = str(input("what will you be betting on? (ex. 'black', 'even', 'low', 'high', or 0-36 \n> "))
        bet_pocket = raw if raw.isdigit() else raw.title()
        if bet_pocket in groups:
            bet_type = "outside"
            break
        elif bet_pocket in pockets:
            bet_type = "inside"
            break
        else:
            print("Sorry, you must enter a number (0, 1..36)\n"
                  "or group (Red, Black, Even, Odd, High, or Low)")

    while True:
        betVal = input("How much would you like to bet? \n$ ")
        if betVal.isdigit():
            betVal = int(betVal)
            if betVal > 0:
                if betVal <= balance:
                    print(f"You bet is ${betVal} on {bet_pocket}")
                    return betVal, bet_pocket, bet_type
                else:
                    print("Sorry you do not have enough money")
            else:
                print("Sorry, you must enter a number greater than 0.")



main()








