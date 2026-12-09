# Examples for 7.2

## Worked example: A class for lamps

A class is a blueprint; kitchen and office are two objects (instances) built from it, each with its own room and on attributes. self is the particular lamp a method was called on: kitchen.switch() runs switch with self set to kitchen. __init__ runs automatically when you create an object; chapter 9 covers it in depth.

## Example 1: A bank account that remembers its balance

Each account keeps its own balance between calls, which is the whole point of an object. The last line shows what `ben.deposit(5)` really does: the class's function is called with `ben` as `self`.

## Example 2: Methods that use other methods

Methods call each other through `self` (`self.area()`). `scaled` returns a brand new Rectangle instead of changing this one, so `r` keeps its size, and the call can be chained with `.describe()`.
