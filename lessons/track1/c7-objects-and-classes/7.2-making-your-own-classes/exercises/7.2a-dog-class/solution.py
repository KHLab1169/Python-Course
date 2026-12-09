class Dog:
    def __init__(self, name):
        self.name = name                  # store the name on this dog

    def speak(self):
        return f"{self.name} says woof!"  # self.name is this dog's name


rex = Dog("Rex")
fido = Dog("Fido")
print(rex.speak())     # Rex says woof!
print(fido.speak())    # Fido says woof!