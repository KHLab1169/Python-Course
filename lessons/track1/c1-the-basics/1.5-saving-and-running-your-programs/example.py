# pizza.py
# Works out how many slices each person gets.
# Run it with:  python pizza.py   (or python3 pizza.py on macOS and Linux)

pizzas = 3
slices_per_pizza = 8
people = 5

total_slices = pizzas * slices_per_pizza
print("Total slices:", total_slices)
print("Each person gets", total_slices // people, "slices")
print("Slices left over:", total_slices % people)