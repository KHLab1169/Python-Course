class Screen:
    def show(self, message):
        print("SCREEN:", message)


class Logbook:
    def __init__(self):
        self.lines = []

    def show(self, message):
        self.lines.append(message)


def announce(outputs, message):
    for output in outputs:        # no isinstance checks needed
        output.show(message)


book = Logbook()
announce([Screen(), book], "Train is delayed")
print("Logbook has:", book.lines)
