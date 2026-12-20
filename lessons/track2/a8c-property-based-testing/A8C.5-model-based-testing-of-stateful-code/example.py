import random


class CachedStore:
    def __init__(self):
        self.data, self.fast = {}, {}

    def put(self, key, value):
        self.data[key] = self.fast[key] = value

    def get(self, key):
        return self.fast.get(key, self.data.get(key))

    def delete(self, key):
        return self.data.pop(key, None) is not None  # bug: forgets self.fast


def model_test(make, runs=200, seed=0):
    rng = random.Random(seed)
    for run in range(runs):
        real, model, steps = make(), {}, []
        for _ in range(rng.randint(1, 10)):
            op, key = rng.choice(["put", "get", "delete"]), rng.choice("abc")
            if op == "put":
                value = rng.randint(0, 9)
                steps.append(f"put({key!r}, {value})")
                real.put(key, value)
                model[key] = value
            elif op == "get":
                steps.append(f"get({key!r})")
                if real.get(key) != model.get(key):
                    return f"run {run}: {' -> '.join(steps)} gave {real.get(key)}, the model says {model.get(key)}"
            else:
                steps.append(f"delete({key!r})")
                real.delete(key)
                model.pop(key, None)
    return "no disagreement"


print(model_test(CachedStore))
