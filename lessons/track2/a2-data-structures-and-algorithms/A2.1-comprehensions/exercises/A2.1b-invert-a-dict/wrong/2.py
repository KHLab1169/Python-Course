from collections import defaultdict


def invert(d):
    result = {}
    for key, value in d.items():
        result.setdefault(value, []).append(key)
    return result


def invert_dd(d):
    result = defaultdict(list)
    for key, value in d.items():
        result[key].append(value)
    return dict(result)


if __name__ == "__main__":
    data = {"a": 1, "b": 2, "c": 1}
    assert invert(data) == {1: ["a", "c"], 2: ["b"]}
    assert invert_dd(data) == invert(data)
    print(invert(data))
