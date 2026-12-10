# Abstract animal

Make Animal an abstract class with an abstract sound method. Show that Animal() fails and a Cat subclass works.

## Hints

- Import ABC and abstractmethod from the abc module, and write class Animal(ABC):.
- Mark sound with @abstractmethod on the line above def sound(self):. The body can be just a docstring.
- Cat(Animal) defines its own sound. Creating a Cat works; creating an Animal raises a TypeError.

## Explanation

An abstract class is a promise: every subclass must fill in the abstract methods. Animal can still provide shared behaviour such as speak, which relies on sound existing. A common mistake is forgetting to inherit from ABC: without it, @abstractmethod has no effect and Animal() works.
