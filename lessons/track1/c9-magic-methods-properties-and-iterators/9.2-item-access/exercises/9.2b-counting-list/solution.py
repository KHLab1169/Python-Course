class CounterList(list):
    def __init__(self, *args):
        super().__init__(*args)          # let list do its normal setup
        self.reads = 0

    def __getitem__(self, index):
        self.reads += 1                  # count the read
        return super().__getitem__(index)


cl = CounterList(range(10))
print(cl[2] + cl[4])     # 6
print(cl.reads)          # 2
cl.reverse()             # every list method still works
print(cl[0], cl.reads)   # 9 3