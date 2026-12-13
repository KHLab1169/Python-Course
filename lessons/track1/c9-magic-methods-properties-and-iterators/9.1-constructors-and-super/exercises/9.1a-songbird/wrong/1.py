class Bird:
    def __init__(self):
        self.hungry = True

    def eat(self):
        if self.hungry:
            print("Yum, that hit the spot.")
            self.hungry = False
        else:
            print("No thanks, I'm full.")


class SongBird(Bird):
    def __init__(self, song="Fa la la!"):
        self.song = song

    def sing(self):
        print(self.song)


robin = SongBird()
robin.sing()
