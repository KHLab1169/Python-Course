mine = ["Ada", "Grace", "Linus", "Guido"]
yours = ["Guido", "Margaret", "Ada", "Ken"]

my_set = set(mine)
your_set = set(yours)

print("Friends in common:", sorted(my_set & your_set))
print("Only my friends:  ", sorted(my_set - your_set))
print("Everyone:         ", sorted(my_set | your_set))