# 1- import the random module
import random

# 2 - create subjects, actions and places or things lists
subjects = [
    "Donald Trump",
    "Joe Biden",
    "Elon Musk",
    "Kim Kardashian",
    "Mark Zuckerberg"
]

actions = [
    "buys a new island",
    "launches a new social media platform",
    "announces a new space mission",
    "reveals a shocking secret",
    "gets into a heated argument with a celebrity"
]

places_or_things = [
        "in the Bahamas",
        "on Mars",
        "at a secret location",
        "in a luxury hotel",
        "during a live broadcast"
]                   

# 3 - start the headline generation loop
while True:
    # 4 - randomly select a subject, action, and place or thing
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    # 5 - create the headline
    headline = f" BREAKINGF NEWS: {subject} {action} {place_or_thing}"

    # 6 - print the headline
    print("\n" + headline)

    # 7 - ask the user if they want to generate another headline
    user_input = input("Do you want to generate another headline? (yes/no): ").strip()
    if user_input.lower() != "yes":
        break 
    
#printing the goodbye message
print("Thank you for using the Fake News Headline Generator!")

print("Goodbye!")
