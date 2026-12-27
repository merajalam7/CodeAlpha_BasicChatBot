
def chatbot():
    print("================================")
    print("     WELCOME TO PYTHON CHATBOT")
    print("================================")
    print("Bot: Hello! How can I help you?")
    print("Bot: Type 'bye' to exit.")

    while True:

        user_input = input("You: ").lower().strip()

        if user_input == "hello" or user_input == "hi":
            print("Bot: Hi! Nice to meet you.")

        elif user_input == "how are you":
            print("Bot: I'm fine, thanks!")

        elif user_input == "what is your name":
            print("Bot: I am Python Chatbot.")

        elif user_input == "who created you":
            print("Bot: I was created using Python.")

        elif user_input == "help":
            print("Bot: Sure! How can I help you?")

        elif user_input == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        else:
            print("Bot: Sorry, I don't understand.")

# Start chatbot
chatbot()