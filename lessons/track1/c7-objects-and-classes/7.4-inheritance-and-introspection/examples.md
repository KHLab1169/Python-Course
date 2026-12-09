# Examples for 7.4

## Worked example: Vehicles that share and override

Car and Bike inherit describe from Vehicle without repeating it. Bike overrides wheels and adds a ring method of its own. isinstance, issubclass, hasattr and getattr let a program ask questions about objects while it runs.

## Example 1: Extending with super()

`Manager` reuses Employee's setup and its `describe` method, changing only the cost. Because `describe` calls `self.yearly_cost()`, a Manager automatically uses its own version. A Manager is also an Employee, as `isinstance` confirms.

## Example 2: Asking objects about themselves

`isinstance` accepts every kind of Shape, including ones written later. `getattr` reads an attribute named by a string, which is useful when the name comes from data, and its third argument is a default for missing attributes.
