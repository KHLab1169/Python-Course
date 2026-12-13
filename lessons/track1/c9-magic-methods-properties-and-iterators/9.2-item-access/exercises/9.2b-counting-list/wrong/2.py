class CounterList(list):
    reads = 0

    def get(self, index):
        self.reads += 1
        return self[index]


cl = CounterList(range(10))
print(cl.get(2) + cl.get(4), cl.reads)
