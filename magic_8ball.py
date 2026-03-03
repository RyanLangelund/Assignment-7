"""
-----------------------------------------------------------------------
ASSIGNMENT 7B: THE MAGIC 8 BALL
-----------------------------------------------------------------------
[ ] 1. Header Docstring included.
[ ] 2. RESPONSES is a tuple containing at least 8 string options.
[ ] 3. Program uses a 'while True' loop to keep the game running.
[ ] 4. random.choice() selects the answer from the tuple.
[ ] 5. Logic checks if "quit" is in the user input to break the loop.
-----------------------------------------------------------------------
Name: Ryan Langelund
-----------------------------------------------------------------------
"""

import random

RESPONSES = (
    "Yes",
    "No",
    "Maybe",
    "Ask again later",
    "Definitely",
    "Very doubtful",
    "Without a doubt",
    "Signs point to yes",
)

print("Welcome to the Digital Oracle!")

while True:
    user_input = input("Ask a question (type 'quit' to exit): ")

    clean_input = user_input.strip().lower()

    if "quit" in clean_input:
        print("Goodbye!")
        break

    answer = random.choice(RESPONSES)
    print("Oracle says:", answer)
