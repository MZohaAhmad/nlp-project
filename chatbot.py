def chatbot(user_input):
    user_input = user_input.lower()
    tokens = user_input.split()

    if "hello" in tokens or "hi" in tokens:
        return "Hello! How can I help you?"
    if "name" in tokens:
        return "I am a simple NLP chatbot."
    if "time" in tokens:
        return "I cannot tell time yet, but I'm learning!"
    if "bye" in tokens:
        return "Goodbye! Have a nice day."
    return "Sorry, I didn't understand that."


def run_chatbot():
    while True:
        msg = input("You: ")
        if msg.lower() == "exit":
            break
        print("Bot:", chatbot(msg))


if __name__ == "__main__":
    run_chatbot()
