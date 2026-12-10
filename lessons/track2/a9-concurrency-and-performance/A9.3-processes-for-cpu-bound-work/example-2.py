import pickle

def top_level(x):
    return x * 2

for thing in [top_level, [1, 2, 3], {"a": (1, 2)}, lambda x: x * 2]:
    try:
        pickle.dumps(thing)
        print("picklable:    ", getattr(thing, "__name__", type(thing).__name__))
    except (pickle.PicklingError, AttributeError) as error:
        print("NOT picklable:", getattr(thing, "__name__", "?"), "-", type(error).__name__)

big = list(range(1_000_000))
print("a million ints pickle to about", len(pickle.dumps(big)) // 1_000_000, "MB that must be copied to a worker")