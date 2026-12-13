class CounterList(list):
    def __init__(self, *args):
        super().__init__(*args)
        self.reads = 0

    def __getitem__(self, index):
        self.reads += 1
        return self[index]


cl = CounterList(range(10))
print(len(cl))
