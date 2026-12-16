
import random
from adafruit_circuitplayground.express import cpx
import time

score = 0

while True:
    player_total = 0
    dealer_total = 0

    print("\n--- TWEenTY ONE ---")
    print("Your score:", score)
    print("Press Button A to hIT")
    print("Press Button B to STAY")

    while True:
        if cpx.button_a:
            card = random.randint(1, 10)
            player_total += card

            print("You got:", card)
            print("Your total:", player_total)

            time.sleep(0.3)

            if player_total > 21:
                print("BUST! You lose , im so effing sorry!")
                break

            if player_total == 21:
                print("YOU GOT 21! YOU WINNN ATYAYAYAYAYY!")
                score += 2
                break

            while cpx.button_a:
                pass

        elif cpx.button_b:
            print("You chose to stay!")
            break

        time.sleep(0.1)

    if player_total < 21:
        while dealer_total < 17:
            card = random.randint(1, 10)
            dealer_total += card

            print("Dealer got:", card)
            print("Dealer total:", dealer_total)

        if dealer_total > 21:
            print("Dealer busts! You win YAYAYAY!")
            score += 1

        elif dealer_total > player_total:
            print("Dealer wins!")

        elif player_total > dealer_total:
            print("You win! Yaay.")
            score += 1

        else:
            print("It's a tie!...!")

    print("\nYour total:", player_total)
    print("Dealer total:", dealer_total)
    print("Your score:", score)
    print("Starting a new round...")

    time.sleep(2)
