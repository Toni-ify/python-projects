from game_data import data
import random

# 🔄 Get a random entry from the dataset
def get_random_data():
    return random.choice(data)

# 📝 Format the data for display
def format_data(entry):
    name = entry['name']
    description = entry['description']
    country = entry['country']
    return f"{name}, a {description}, from {country}."

# 🆚 Compare follower counts and return 'A' or 'B' based on who has more
def get_winner(option_a, option_b):
    if option_a['follower_count'] > option_b['follower_count']:
        return 'A'
    else:
        return 'B'

# 🎮 Game setup
score = 0
game_on = True
option_a = get_random_data()

while game_on:
    option_b = get_random_data()

    # Ensure option_b is not the same as option_a
    while option_b == option_a:
        option_b = get_random_data()

    print(f"\nCompare A: {format_data(option_a)}")
    print(f"Against B: {format_data(option_b)}")

    # 🗳️ Get user input
    guess = input("Who has more followers? Type 'A' or 'B': ").strip().upper()
    correct_answer = get_winner(option_a, option_b)

    # ✅ Check if the guess is correct
    if guess == correct_answer:
        score += 1
        print(f"✅ You're right! Current score: {score}.")
        # The winner becomes the next option A
        option_a = option_b
    else:
        print(f"❌ Sorry, that's wrong. Final score: {score}.")
        game_on = False