from abc import ABC, abstractmethod


class Animal(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def sound(self):
        """Each kind of animal must say what sound it makes."""

    def speak(self):                     # an ordinary method subclasses inherit
        return f"{self.name} says {self.sound()}"


class Cat(Animal):
    def sound(self):
        return "meow"


tom = Cat("Tom")
print(tom.speak())                   # Tom says meow
print(isinstance(tom, Animal))       # True

# Animal("generic") stops the program with:
# TypeError: Can't instantiate abstract class Animal without an
# implementation for abstract method 'sound'
# Uncomment the next line to see it for yourself:
# Animal("generic")