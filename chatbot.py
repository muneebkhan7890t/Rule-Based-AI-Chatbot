print("AI Chatbot Started")
print("Type 'bye' to exit")

while True:

    user = input("You: ").lower()

    if any(word in user for word in ["hi", "hello", "hey"]):
        print("Bot: Hello!")

    elif "name" in user:
        print("Bot: My name is Smart Bot.")

    elif "how are you" in user:
        print("Bot: I am fine, thanks.")

    elif "python" in user:
        print("Bot: Python is a popular programming language.")

    elif "ai" in user:
        print("Bot: AI means Artificial Intelligence.")

    elif user == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Please ask something else.")