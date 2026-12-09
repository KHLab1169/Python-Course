# Shapes

Write a Shape class whose area method returns 0, and Rectangle and Circle subclasses that override it. Loop over a list of shapes and print each area.

## Hints

- Shape gets one method, area, that returns 0. Rectangle(Shape) and Circle(Shape) each get an __init__ and their own area.
- A rectangle's area is width * height; a circle's is math.pi * radius ** 2 (math.pi needs import math, from lesson 5.1; the starter has it).
- Put Rectangle(3, 4), Circle(1) and Shape() in a list and call .area() on each in a for loop.

## Explanation

The loop calls area() on every shape without knowing which kind it is; each object runs its own version. That is inheritance plus polymorphism working together. A common mistake is spelling the overriding method differently (Area or get_area): then the subclass silently uses Shape.area and every area comes out as 0.
