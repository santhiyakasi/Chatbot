def chatbot():

    name = ""

    print("Chatbot: Hello! Welcome to Python Chatbot.💫")
    print("Chatbot: Ask me anything. Type 'bye' to exit.")

    while True:

        message = input("You: ").lower()

        if "hello" in message or "hi" in message:
            print("Chatbot: Hi! Nice to meet you.❤️")

        elif "how are you" in message:
            print("Chatbot: I'm fine😊, thank you! How about you?")

        elif "i'm good" in message or "fine" in message:
            print("Chatbot: 💖Glad to hear that!")

            name = input("Chatbot: What is your name? ")
            print("Chatbot: Nice to meet you😍",name)

        elif "your name" in message:
            print("Chatbot: My name is Python Chatbot.")

        elif "what can you do" in message:
            print("Chatbot: I can answer simple questions.")

        elif "python" in message:
            print("Chatbot: Python is a programming language.")

        elif "what is my name" in message:
            if name:
                print("Chatbot: Your name is", name)
            else:
                print("Chatbot: I don't know your name yet.")

        elif "thank you" in message:
            print("Chatbot: You're welcome!")

        elif "bye" in message:
            print("Chatbot: Goodbye👋 Have a nice day.")
            break

        else:
            print("Chatbot: Sorry, I don't understand.")


chatbot()