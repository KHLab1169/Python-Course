class Widget:
    count = 0                       # shared by the class and all instances

    def __init__(self, name):
        self.name = name            # belongs to this instance only
        Widget.count += 1


class BuggyWidget:
    count = 0

    def __init__(self):
        self.count += 1             # reads the class value, writes a NEW instance attribute


if __name__ == "__main__":
    a, b, c = Widget("a"), Widget("b"), Widget("c")
    print("Widget.count:", Widget.count, "seen from b:", b.count)
    print("a has its own attributes:", a.__dict__)

    x, y = BuggyWidget(), BuggyWidget()
    print("BuggyWidget.count:", BuggyWidget.count, "x.count:", x.count, x.__dict__)
    assert Widget.count == 3 and BuggyWidget.count == 0