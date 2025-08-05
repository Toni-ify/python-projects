import random

# List of card values. Ace is 11, face cards (Jack, Queen, King) are all 10
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

# Store the player's and computer's cards
player_cards = []
computer_cards = []

# Function to draw a random card from the deck
def get_random_num():
    number = random.choice(cards)
    return number

# Deal two cards to the player initially
for num in range(0, 2):
    player_cards.append(get_random_num())

# Deal one card to the computer initially
computer_cards.append(get_random_num())

# Function to add a new card to a player or computer's hand
def add_new_card(card):
    card.append(get_random_num())

# Calculate the total of a list of cards
def add_card_total(card_list):
    card_total = 0
    for card in card_list:
        card_total += card
    return card_total

# If total goes above 21 and hand contains an Ace (11), convert it to 1
def check_ace(card_list):
    if add_card_total(card_list) > 21:
        for i in range(len(card_list)):
            if card_list[i] == 11:
                card_list[i] = 1

# Get the current player score after checking for Aces
def get_player_score():
    check_ace(player_cards)
    return add_card_total(player_cards)

# Get the computer's score after checking for Aces
def get_computer_score():
    check_ace(computer_cards)
    return add_card_total(computer_cards)

# Determine the winner based on scores
def get_result(player_score, computer_score):
    p_score = player_score()
    c_score = computer_score()
    
    if p_score > 21 and c_score > 21:
        print("Both players went over 21. It's a draw!")
    elif p_score > 21:
        print("You went over 21. You lose!")
    elif c_score > 21:
        print("Computer went over 21. You win!")
    elif p_score > c_score:
        print("You win!")
    elif p_score < c_score:
        print("You lose!")
    else:
        print("It's a draw!")




# Game loop control variable
is_continue = True

while is_continue:
    game_choice = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")

    if game_choice == 'y':
        print(f"Your cards: {player_cards}, current score: {get_player_score()}")
        print(f"Computer's first card: {get_computer_score()}")


        is_new_card = True

        while is_new_card:
            new_card = input("Type 'y' to get another card, type 'n' to pass: ")
            
            if new_card == 'y':
                add_new_card(player_cards)
                add_new_card(computer_cards)

                print(f"Your cards: {player_cards}, current score: {get_player_score()}")

                print(f"Computer's first card: {computer_cards[0]}")
              
                if get_player_score() > 21 or get_computer_score() > 21:
                   # Show both hands and results
                    print(f"Your final hand: {player_cards}, final score: {add_card_total(player_cards)}")
                    print(f"Computer's final hand: {computer_cards}, final score: {add_card_total(computer_cards)}")
                    get_result(get_player_score, get_computer_score)

                    # End both inner and outer loops
                    is_new_card = False
                    is_continue = False
                elif get_player_score() == 21 or get_computer_score() == 21:
                    # Show both hands and results
                    print(f"Your final hand: {player_cards}, final score: {add_card_total(player_cards)}")
                    print(f"Computer's final hand: {computer_cards}, final score: {add_card_total(computer_cards)}")
                    get_result(get_player_score, get_computer_score)

                    # End both inner and outer loops
                    is_new_card = False
                    is_continue = False
            else:
                print(f"Your final hand: {player_cards}, final score: {add_card_total(player_cards)}")
                print(f"Computer's final hand: {computer_cards}, final score: {add_card_total(computer_cards)}")
              
                get_result(get_player_score, get_computer_score)

                is_new_card = False
                is_continue = False
    else:
        is_continue = False