def add_buggy(item, bucket=[]):
    bucket.append(item)
    return bucket


print(add_buggy("a"))   # ['a']
print(add_buggy("b"))   # ['a', 'b']  <- the same list again
# The default list is built once, when def runs, and every call that omits
# bucket shares and mutates that single list.


def add(item, bucket=None):
    if bucket is None:
        bucket = []      # a fresh list on every call
    bucket.append(item)
    return bucket


if __name__ == "__main__":
    assert add("a") == ["a"]
    assert add("b") == ["b"]
    mine = ["x"]
    assert add("y", mine) == ["x", "y"]
    print("fixed version passes")