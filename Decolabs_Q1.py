# 🤖 Smart Rule-Based AI Chatbot

import random
import time

# Bot introduction
print("\n🤖 Nova AI Chatbot Activated!")
print("Type 'bye' anytime to exit.\n")

# Greeting responses
greetings = [
    "Hello there 👋",
    "Hi! Nice to meet you 😊",
    "Hey! How can I help you today?"
]

# Joke responses
jokes = [
    "Why do programmers hate bugs? Because they make life byte-sized 😂",
    "Why did Python go to school? To improve its class 🐍",
    "I would tell you a coding joke... but it needs debugging 😅"
]

# Infinite chatbot loop
while True:

    # Taking user input
    user = input("You: ").lower()

    # Small delay for realistic feeling
    time.sleep(1)

    # Greeting conditions
    if user in ["hi", "hello", "hey","hii"]:
        print("Bot:", random.choice(greetings))

    # Asking bot status
    elif "how are you" in user:
        print("Bot: I'm functioning perfectly 😎")

    # Asking bot name
    elif "your name" in user:
        print("Bot: I'm Nova — your AI assistant 🤖")

    # Asking creator
    elif "created you" in user:
        print("Bot: I was created using Python and logic-based AI.")

    # Asking time
    elif "time" in user:
        current_time = time.strftime("%I:%M %p")
        print("Bot: Current time is", current_time)

    # Joke feature
    elif "joke" in user:
        print("Bot:", random.choice(jokes))

    # Motivation feature
    elif "motivate me" in user:
        print("Bot: Keep learning 🚀 Small progress every day becomes success.")

    # Exit condition
    elif user == "bye":
        print("Bot: Goodbye 👋 Have an amazing day!")
        break

    # Unknown response
    else:
        print("Bot: Hmm... I’m still learning that 😅")