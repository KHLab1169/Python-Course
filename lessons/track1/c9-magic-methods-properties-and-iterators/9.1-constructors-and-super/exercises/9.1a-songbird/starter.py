class Bird:
    def __init__(self):
        self.hungry = True

    def eat(self):
        pass

class SongBird(Bird):
    pass  # add a sound, and call super().__init__()
