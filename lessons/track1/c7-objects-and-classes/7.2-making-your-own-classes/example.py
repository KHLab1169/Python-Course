class Lamp:
    """A lamp that can be switched on and off."""

    def __init__(self, room):
        self.room = room      # each lamp remembers its own room
        self.on = False       # and starts switched off

    def switch(self):
        self.on = not self.on
        state = "on" if self.on else "off"
        print(f"The {self.room} lamp is now {state}.")


kitchen = Lamp("kitchen")
office = Lamp("office")
kitchen.switch()
kitchen.switch()
office.switch()
print(kitchen.on, office.on)