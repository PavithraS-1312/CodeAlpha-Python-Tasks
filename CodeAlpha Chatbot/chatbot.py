print("Chatbot started. Type 'bye' to exit.")

while True:
    msg=input("Enter input:").lower()
    if msg=='bye':
        print("Goodbye!")
        break

    elif msg in ['hi', 'hello', 'hey there']:
        print("Hi!")

    elif msg in ['how are you', 'how are you?']:
        print("I'm fine, thanks!")

    elif msg in ['what is your name', 'what is your name?']:
        print("I'm a simple chatbot")

    elif msg=='help':
        print("You can say hello, ask my name, an type 'bye' to exit.")

    elif msg=='thanks':
        print("You're welcome!")

    elif msg == 'time':
        print("I cannot tell time yet 😄")
        
    else:
        print("Sorry, I didn't understand that")
    