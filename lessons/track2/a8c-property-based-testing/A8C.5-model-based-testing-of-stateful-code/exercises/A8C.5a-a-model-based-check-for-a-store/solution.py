import random


def check_store(make_store):
    """Run random sequences of put/get/delete on fresh stores, comparing each with a dict model.
    Raise AssertionError, with the steps so far, at the first disagreement."""
    rng = random.Random(0)
    keys = [f"k{n}" for n in range(12)]  # few enough to collide, enough to pass 8 items
    for _ in range(300):
        store, model, steps = make_store(), {}, []
        for _ in range(rng.randint(1, 40)):
            op, key = rng.choice(["put", "put", "get", "delete"]), rng.choice(keys)
            if op == "put":
                value = rng.randint(0, 99)
                steps.append(f"put({key!r}, {value})")
                store.put(key, value)
                model[key] = value
            elif op == "get":
                steps.append(f"get({key!r})")
                assert store.get(key) == model.get(key), f"{' -> '.join(steps)}: got {store.get(key)!r}, expected {model.get(key)!r}"
            else:
                steps.append(f"delete({key!r})")
                expected = key in model
                model.pop(key, None)
                got = store.delete(key)
                assert got == expected, f"{' -> '.join(steps)}: delete returned {got!r}, expected {expected!r}"
            assert len(store) == len(model), f"{' -> '.join(steps)}: len is {len(store)}, expected {len(model)}"
            for k in keys:
                assert store.get(k) == model.get(k), f"{' -> '.join(steps)}: get({k!r}) is {store.get(k)!r}, expected {model.get(k)!r}"


class Store:
    def __init__(self):
        self.data = {}

    def put(self, key, value):
        self.data[key] = value

    def get(self, key):
        return self.data.get(key)

    def delete(self, key):
        return self.data.pop(key, None) is not None

    def __len__(self):
        return len(self.data)


if __name__ == "__main__":
    check_store(Store)
    print("Store agrees with the model")
