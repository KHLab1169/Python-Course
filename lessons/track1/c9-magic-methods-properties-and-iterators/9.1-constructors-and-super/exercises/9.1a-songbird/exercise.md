# Songbird

Write a Bird class whose __init__ sets hungry = True and an eat method. Write a SongBird subclass that adds a sound and still gets hungry from Bird through super().

## Hints

- Bird.__init__ sets self.hungry = True. eat checks self.hungry, prints a message, and sets it to False.
- SongBird(Bird) needs its own __init__ to store the song, and that __init__ must call super().__init__() first.
- Try leaving out the super() line and calling eat: the error message shows why it is needed.

## Explanation

SongBird's __init__ replaces Bird's, so Bird's setup only happens if you call it with super().__init__(). Leave that line out and robin.eat() fails with AttributeError: 'SongBird' object has no attribute 'hungry'. Calling super() first and then adding your own attributes is the usual order.
