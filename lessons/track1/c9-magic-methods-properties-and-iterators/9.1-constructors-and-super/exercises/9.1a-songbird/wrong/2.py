class Bird:
    def __init__(self):
        hungry = True

    def eat(self):
        print("Yum, that hit the spot.")


class SongBird(Bird):
    def __init__(self, song="Fa la la!"):
        super().__init__()
        self.song = song

    def sing(self):
        print(self.song)


robin = SongBird()
robin.sing()
robin.eat()
