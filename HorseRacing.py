import time
import random

def race(money):
    if money <= 0:
        print("looks like you are out of cash, get a job")
        exit()
    horses = ["Horsemeat", "Secretariat", "Gluestick", "Usain"]
    horsemeat = 0
    secretariat = 0
    gluestick = 0
    usain = 0
    print("Horse race starting soon")
    print("You have $", money)
    print("Horse list:" , horses)
    print("Choose a horse to bet on")
    player_horse = input()
    print("How much do you want to bet?")
    bet = int(input())
    if player_horse not in horses:
        print("Sorry, that's not a horse")
        return money
    if bet > money:
        print("You dont have enough money to bet that")
        return money
    if bet <= 0:
        print("You must bet more than 0 dollars")
        return money
    while horsemeat < 10 and secretariat < 10 and gluestick < 10 and usain < 10:
        move = random.randint(0, 3)
        if move == 0:
            horsemeat = horsemeat + 1
        if move == 1:
            secretariat = secretariat + 1
        if move == 2:
            gluestick = gluestick + 1
        if move == 3:
            usain = usain + 1
        time.sleep(0.5)
        print("Horsemeat:   ", "-" * horsemeat, ">")
        print("Secretariat: ", "-" * secretariat, ">")
        print("Gluestick:   ", "-" * gluestick, ">")
        print("Usain:       ", "-" * usain, ">")
        print()
        print()
        print()
        print()
    if horsemeat == 10:
        print("Horsemeat won!")
        win_horse = "Horsemeat"
    if secretariat == 10:
        print("Secretariat won!")
        win_horse = "Secretariat"
    if gluestick == 10:
        print("Gluestick won!")
        win_horse = "Gluestick"
    if usain == 10:
        print("Usain won!")
        win_horse = "Usain"
    if win_horse == player_horse:
        print("You won  $", bet * 4)
        money = money + bet * 4
    else:
        print("You lose $", bet)
        money = money - bet
    print("You now have $", money)
    return money

def main():
    money = 100
    money = race(money)
    quit = False
    while quit == False:
        print("Would you like to play again? Y or N")
        choice = input()
        if choice == "Y":
            print("!!", money)
            money = race(money)
        else:
            quit = True
main()
