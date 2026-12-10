# Dog class

Write a Dog class with a name attribute and a speak() method. Create two dogs and make them speak.

## Hints

- Start with class Dog: and an __init__(self, name) method that stores the name on self.
- speak also takes self as its first parameter, so it can read self.name.
- Create the dogs with Dog("Rex") and Dog("Fido"), then call rex.speak() and fido.speak().

## Explanation

Each Dog object has its own name attribute, set in __init__. When you call rex.speak(), Python passes rex in as self, so self.name is "Rex". The most common beginner mistake is leaving self out of a method's parameters: def speak(): fails with a TypeError saying it takes 0 arguments but 1 was given.
