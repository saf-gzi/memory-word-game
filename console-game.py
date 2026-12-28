import random
import time
import os
import subprocess

# variables
categories = {
    "animals": ["dog", "cat", "rabbit", "fox", "lion", "elephant", "bat", "eagle",
                "penguin", "ostrich", "cobra", "chameleon", "squid", "octopus",
                "crab", "hummingbird", "tiger", "zebra", "giraffe", "kangaroo",
                "panda", "koala", "wolf", "bear", "deer", "monkey", "turtle",
                "shark", "whale", "owl"],
    "fruits": ["apple", "banana", "orange", "peach", "grape", "apricot", "avocado",
               "plum", "kiwi", "tangerine", "lemon", "lime", "grapefruit",
               "strawberry", "blueberry", "raspberry", "cranberry", "cherry",
               "mango", "pineapple", "papaya", "dragonfruit", "passionfruit",
               "guava", "jackfruit", "starfruit", "lychee", "watermelon",
               "cantaloupe", "honeydew", "fig", "pear", "coconut"],
    "colors": ["red", "blue", "green", "purple", "orange", "pink", "teal",
                "maroon", "grey", "black", "white", "yellow", "brown", "beige",
                "cream", "ivory", "magenta", "burgundy", "emerald", "olive",
                "aqua", "cyan", "navy", "violet", "lavender", "gold", "silver",
                "coral", "turquoise", "indigo"]
}

WIN_LENGTH = 30
TIME_LIMIT = 10

sequence = []
playing = True

# check if player chosen word is valid
def get_valid_word(category):
    valid = False
    word = ""

    while not valid:
        word = input("Enter a word in this category: ").strip().lower()

        if word in categories[category]:
            valid = True
        else:
            print("That word is not in this category. Try again.")

    return word


# asks user to choose mode
print("1. Easy - program picks the words")
print("2. Hard - program picks the words, timed recall")
print("3. Freestyle - you pick the words")
mode = input("Choose a mode (1, 2, or 3): ")
while mode not in ["1", "2", "3"]:
    mode = input("Please enter 1, 2 or 3: ")

# gets category choice from player
print("Categories:", ", ".join(categories.keys())) # shows categories
category = input("Pick a category: ").lower() # asks, then takes user's response
# checks if the chosen category exists and keeps looping until
# valid one is chosen
while category not in categories:
    category = input("Not a category. Pick one of " + ", ".join(categories.keys()) + ": ").lower()

# prevents picking out repeat words
deck = categories[category][:]
random.shuffle(deck)

# beginning message
print("Survive", WIN_LENGTH, "rounds to win!")
input("Press Enter when you're ready...")

# game loop
while playing:
    if mode in ["1", "2"]:
        if not deck:
            deck = categories[category][:]
            random.shuffle(deck)
        sequence.append(deck.pop())
    else:
        word = get_valid_word(category)
        while word in sequence:
            print("Already in the list. Choose another.")
            word = get_valid_word(category)
        sequence.append(word)

    print("Memorize:", " ".join(sequence)) # shows the player the word/s list
    time.sleep(1 * len(sequence)) # pause before it disappears (at 1 secs + length of the list)
    subprocess.run("cls" if os.name == "nt" else "clear", shell=True) # clears the line after the pause

    # checks how much time it takes the player to answer the question
    start = time.time()
    # asks the player for a guess and stores it
    if mode == "2":
        guess = input("Type the words back (" + str(TIME_LIMIT) + " seconds): ")
    else:
        guess = input("Type the words back: ")
    guess_clean = guess.replace(" ", "").lower()
    elapsed = time.time() - start
    
    # if the chosen mode was difficult, tell the user if they took too long
    # and crossed the time limit
    if mode == "2" and elapsed > TIME_LIMIT:
        print("Too slow! You took", round(elapsed, 1), "seconds, limit was", TIME_LIMIT)
        print("The list was:", " ".join(sequence))
        print("You survived", len(sequence) - 1, "rounds.")
        playing = False
    # if the player guesses correctly, it continues the loop
    # if the player  is wrong, the correst list is shown and the game ends
    elif guess_clean == "".join(sequence):
        if len(sequence) == WIN_LENGTH:
            print("You did it! All", WIN_LENGTH, "words. You win!")
            playing = False
        else:
            print("Correct! Next round...")
            time.sleep(1)
    else:
        print("Wrong! The list was:", " ".join(sequence))
        print("You survived", len(sequence) - 1, "rounds.")
        playing = False