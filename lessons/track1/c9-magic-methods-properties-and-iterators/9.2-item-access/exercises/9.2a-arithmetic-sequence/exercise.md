# Arithmetic sequence

Write a class that acts like the endless sequence start, start+step, start+2*step and so on, where obj[i] computes the value and single positions can be overridden.

## Hints

- Store start and step in __init__, plus an empty dictionary for positions the user changes.
- __getitem__(self, key) returns the stored value if key is in the dictionary, otherwise start + key * step.
- __setitem__ just stores the value in the dictionary. Raise TypeError for keys that are not ints and IndexError for negative keys.

## Explanation

The values are calculated on demand, so the sequence can be endless without storing anything except the few positions you changed. There is no __len__, because an endless sequence has no length. Be careful with a for loop over it: since __getitem__ never raises IndexError for positive positions, the loop would never end.
