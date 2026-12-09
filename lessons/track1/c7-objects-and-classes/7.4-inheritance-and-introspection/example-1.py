class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def yearly_cost(self):
        return self.salary

    def describe(self):
        return f"{self.name} costs {self.yearly_cost():,} a year"

class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)     # let Employee set name and salary
        self.bonus = bonus

    def yearly_cost(self):                 # override, building on the parent
        return super().yearly_cost() + self.bonus

staff = [Employee("Ada", 60000), Manager("Grace", 80000, 15000)]
for person in staff:
    print(person.describe())
print(isinstance(staff[1], Employee), issubclass(Manager, Employee))