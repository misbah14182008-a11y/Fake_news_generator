# step 1 -: import random module
import random
#step 2 -: Creating lists
subjects=[
    "Shahrukh Khan",
    "Virat Kohli",
    "Nirmala Sitharamam",
    "Rohit Sharma",
    "Salman Khan",
    "Monkeys",
    "Buffalo",
    "Driver"]

actions = [
    "driving",
    "swimming",
    "dances with ",
    "cancels",
    "orders",
    "declare war on ",
    "eats"
]

places=[
    "India gate",
    "eiffel tower",
    "cricket ground",
    "parliament",
    "theater"
]
#step 3 -:loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places)

    headline = f"Breaking News: {subject} {action} {place}"
    print("\n" + headline)

    user_input = input("DO you want another headline ?(Yes or No) ").strip().lower()
    if user_input=="no":
        break

print("\n Thanks for using this fake headline generator.GoodBye ")

