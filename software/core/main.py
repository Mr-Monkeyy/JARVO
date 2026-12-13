#jarvo test code(to see if it works)

def start_jarvo():
    print("===============")
    print("=JARVO=")
    print("===============")
    print("system initialised")
    print("jarvo is online")

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            print("jarvo: shutting off")
            break
    
        print(f"JARVO: Mate im pretty sure you said: {user_input}?")

if __name__ == "__main__":
    start_jarvo()