class Greeter:
    def say_hello(self):
        print("Hello!")

    def say_goodbye(self):
        print("Goodbye!")


g = Greeter()
for word in ["hello", "goodbye", "thanks"]:
    method = getattr(g, "say_" + word, None)   # None if it does not exist
    if method:
        method()
    else:
        print(f"I do not know how to say {word}.")
