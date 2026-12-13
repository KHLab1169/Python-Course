mine = ["Ada", "Grace", "Linus", "Guido"]
yours = ["Guido", "Margaret", "Ada", "Ken"]
print("Friends in common:", sorted(set(mine) & set(yours)))
print("Only my friends:  ", sorted(set(yours) - set(mine)))
print("Everyone:         ", mine + yours)
