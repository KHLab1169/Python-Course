shopping = []                    # start with an empty list
shopping.append("milk")          # append adds to the end
shopping.append("bread")
shopping.append("eggs")
shopping.insert(0, "coffee")     # insert at position 0, the front
print("List:", shopping)

shopping.remove("bread")         # remove the first item equal to "bread"
last = shopping.pop()            # pop removes the last item and gives it back
print("Popped:", last)

shopping.sort()                  # sort changes the list in place
print("Sorted:", shopping)