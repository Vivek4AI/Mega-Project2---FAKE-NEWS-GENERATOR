import random

# create subjects
subjects = [
    "Guddu Gulgule",
    "Pappu Panipuriwala",
    "Chintu Chikna",
    "Lallu Lassi",
    "Bablu Biryani",
    "Tingu Tandoori",
    "Bunty Biscuit",
    "Gappu Golgappa",
    "Motlu Mithai",
    "Kallu Kadak Chai"
]

# create actions list
actions = [
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "orders",
    "honks rickshaw",
    "cries over golgappa",
    "hangs lemon-chilli"
]

# places or things
places_or_things = [
    "at Red Fort",
    "in Mumbai local train",
    "a plate of samosa",
    "inside Parliament",
    "during IPL match",
    "at India Gate",
    "at Ganga Ghat",
    "at India-Pakistan border",
    "on the Moon"
]

# while loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f"BREAKING NEWS: {subject} {action} {place_or_thing}!"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()
    if user_input == "no":
        break   

# print goodbye message
print("\nThanks for using the Fake News Generator. Have a fun day!")

