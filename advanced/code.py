
import random
import time
from adafruit_circuitplayground.express import cpx

score = 0

while True:
    deck = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"] * 4
    random.shuffle(deck)

    player_cards = []
    dealer_cards = []

    player_total = 0
    dealer_total = 0

    print("\n--- TwenTY ONE ---")
    print("Your score:", score)
    print("Press Button A to hIT")
    print("Press Button B to STAY")

    while True:
        if cpx.button_a:
            try:
                card = deck.pop()
                player_cards.append(card)

                player_total = 0
                aces = 0

                for card in player_cards:
                    if card == "A":
                        player_total += 11
                        aces += 1
                    elif card in ["J", "Q", "K"]:
                        player_total += 10
                    else:
                        player_total += int(card)

                while player_total > 21 and aces > 0:
                    player_total -= 10
                    aces -= 1

                print("You got:", card)
                print("Your cards:", player_cards)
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

            except (ValueError, IndexError):
                print("Something went wrong with the cards!")
                break

        elif cpx.button_b:
            print("You chose to stay!")
            break

        time.sleep(0.1)

    if player_total < 21:
        while dealer_total < 17 and len(deck) > 0:
            try:
                card = deck.pop()
                dealer_cards.append(card)

                dealer_total = 0
                aces = 0

                for card in dealer_cards:
                    if card == "A":
                        dealer_total += 11
                        aces += 1
                    elif card in ["J", "Q", "K"]:
                        dealer_total += 10
                    else:
                        dealer_total += int(card)

                while dealer_total > 21 and aces > 0:
                    dealer_total -= 10
                    aces -= 1

                print("Dealer got:", card)
                print("Dealer cards:", dealer_cards)
                print("Dealer total:", dealer_total)

            except (ValueError, IndexError):
                print("Something went wrong with the dealer's cards!")
                break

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

    print("\nYour cards:", player_cards)
    print("Your total:", player_total)
    print("Dealer cards:", dealer_cards)
    print("Dealer total:", dealer_total)
    print("Your score:", score)
    print("Starting a new round...")

    time.sleep(2)
