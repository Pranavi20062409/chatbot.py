def chatbot(user):
    if user == "hello":
        return "Hi!"
    elif user == "how are you":
        return "I'm fine, thanks!"
    elif user == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand."

while True:
    user = input("You: ").lower()

    reply = chatbot(user)

    print("Bot:", reply)

    if user == "bye":
        break