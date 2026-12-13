from abc import ABC, abstractmethod


class Animal(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def sound(self):
        """Each kind of animal must say what sound it makes."""


class Cat(Animal):
    def speak(self):
        return f"{self.name} says meow"


print("Cat defined")
