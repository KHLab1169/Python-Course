class Vehicle:
    kind = "vehicle"
    wheels = 4

    def describe(self):
        return f"A {self.kind} with {self.wheels} wheels"


class Car(Vehicle):
    kind = "car"              # everything else comes from Vehicle


class Bike(Vehicle):
    kind = "bike"
    wheels = 2

    def ring(self):
        return "Ring ring!"


for v in [Car(), Bike()]:
    print(v.describe())
print(issubclass(Bike, Vehicle), isinstance(Bike(), Car))
print(hasattr(Bike(), "ring"), hasattr(Car(), "ring"))
print(getattr(Bike(), "wheels"), Bike.__bases__)