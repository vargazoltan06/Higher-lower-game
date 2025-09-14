from game_data import data
from art import logo,vs
import random
from replit import clear

compare_a = random.choice(data)
compare_b = random.choice(data)
if compare_a == compare_b:
    compare_b = random.choice(data)
score = 0
play_more = True

while play_more:
    print(logo)

    print(f"Compare A: {compare_a['name']}, a {compare_a['description']}, from {compare_a['country']}")
    print(vs)
    print(f"Against B: {compare_b['name']}, a {compare_b['description']}, from {compare_b['country']}")

    choice = input("Who has more followers? Type 'A' or 'B': ").lower()

    if choice == "a" and compare_a['follower_count'] > compare_b["follower_count"]:
        score += 1
        clear()
        print(f"You're right! Current score: {score}.")
    elif choice == "b" and compare_b['follower_count'] > compare_a["follower_count"]:
        score += 1
        clear()
        print(f"You're right! Current score: {score}.")
    else:
        play_more = False
        clear()
        print(logo)
        print(f"Sorry that's wrong. Final score: {score}.")

    compare_a = compare_b
    compare_b = random.choice(data)


