from adafruit_circuitplayground.express import cpx
import random
import time

user_points = 0
round_num = 1

while True:
    user_cards = []
    dealer_cards = []

    print()
    print("Round", round_num)
    print("You have", user_points, "points")

    while True:
        print("These are the cards in your hand:")
        for card in user_cards:
            print(card, end=" ")
        print()

        print("Your total is", sum(user_cards))
        print("Press A to hit or B to stay")

        while not cpx.button_a and not cpx.button_b:
            pass

        if cpx.button_a:
            new_card = random.randint(1, 10)
            user_cards.append(new_card)

            print("You drew a", new_card)
            print("Your total is now", sum(user_cards))

            while cpx.button_a:
                time.sleep(0.01)

            time.sleep(0.5)

        else:
            print("You stay.")
            break

        if sum(user_cards) >= 21:
            break

    while sum(dealer_cards) < 17:
        dealer_card = random.randint(1, 10)
        dealer_cards.append(dealer_card)

        print("The dealer drew a", dealer_card)
        print("The dealer's total is now", sum(dealer_cards))

        time.sleep(1)

    print()
    print("RESULTS")

    print("These are the cards in your hand:")
    for card in user_cards:
        print(card, end=" ")
    print()
    print("Your total was", sum(user_cards))

    print("These are the cards in the dealer's hand:")
    for card in dealer_cards:
        print(card, end=" ")
    print()
    print("The dealer's total was", sum(dealer_cards))

    if sum(user_cards) > 21:
        print("You busted. The dealer wins.")

    elif sum(user_cards) == 21 and sum(dealer_cards) == 21:
        print("You both got 21. It is a tie.")

    elif sum(user_cards) == 21:
        print("You got 21! You win 2 points!")
        user_points = user_points + 2

    elif sum(dealer_cards) > 21:
        print("The dealer busted. You win 1 point!")
        user_points = user_points + 1

    elif sum(user_cards) > sum(dealer_cards):
        print("You beat the dealer. You win 1 point!")
        user_points = user_points + 1

    elif sum(user_cards) < sum(dealer_cards):
        print("The dealer beat you.")

    else:
        print("It is a tie.")

    print("Your total score is", user_points)

    round_num = round_num + 1
    time.sleep(1)