responses = {
    'hello': 'Hi there! How can I help you today?',
    'hi': 'Hello! How can I help you today?',
    'how are you': 'I am just a bunch of rules, but I am doing great!',
    'what is your name': 'I am a simple rule-based chatbot built with Python.',
    'help': 'You can talk to me about greetings, my name, or just say bye to exit.',
    'thanks': 'You are welcome!',
    'thank you': 'You are welcome!',
    'bye': 'Goodbye! Have a nice day.',
    'exit': 'Goodbye! Have a nice day.'
}

exit_commands = ('bye', 'exit', 'quit')


def get_response(user_input):
    return responses.get(user_input, "I do not understand. Type 'help' to see what I can do.")


def main():
    print("Chatbot: Hello! I'm your rule-based assistant. Type 'bye' to exit.")

    while True:
        raw_input_text = input("You: ")
        clean_input = raw_input_text.lower().strip()

        if clean_input in exit_commands:
            print("Chatbot:", get_response(clean_input))
            break

        reply = get_response(clean_input)
        print("Chatbot:", reply)


if __name__ == "__main__":
    main()
