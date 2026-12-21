"""Hidden tests for exercise A8C.5a, "A model-based check for a store".

Each function is one graded case: @case gives its name and input, and the body is the check. The
course's grader runs the body with the learner's names in scope, plus out, ns, capture, rerun and
code (see lessons/README.md). The functions are never called here."""

from tools.lessons import case


@case('A correct store passes')
def test_a_correct_store_passes():
    class GoodStore:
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


    class CrashesOnMissingDelete(GoodStore):
        def delete(self, key):
            del self.data[key]
            return True


    class CountsOverwrites(GoodStore):
        def __init__(self):
            super().__init__()
            self.count = 0

        def put(self, key, value):
            self.data[key] = value
            self.count += 1

        def delete(self, key):
            found = self.data.pop(key, None) is not None
            self.count -= found
            return found

        def __len__(self):
            return self.count


    class StaleAfterDelete(GoodStore):
        def __init__(self):
            super().__init__()
            self.cache = {}

        def put(self, key, value):
            self.data[key] = self.cache[key] = value

        def get(self, key):
            return self.cache.get(key, self.data.get(key))


    class LosesAKeyWhenItGrows(GoodStore):
        def put(self, key, value):
            if len(self.data) == 8 and key not in self.data:
                self.data = dict(list(self.data.items())[1:])  # the resize drops the oldest key
            self.data[key] = value

    def catches(make_store):
        try:
            check_store(make_store)
        except Exception:
            return True
        return False

    try:
        check_store(GoodStore)
    except Exception as error:
        raise AssertionError(f"your check failed on a correct store: {type(error).__name__}: {error}") from None


@case('Catches a crash and a wrong length')
def test_catches_a_crash_and_a_wrong_length():
    class GoodStore:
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


    class CrashesOnMissingDelete(GoodStore):
        def delete(self, key):
            del self.data[key]
            return True


    class CountsOverwrites(GoodStore):
        def __init__(self):
            super().__init__()
            self.count = 0

        def put(self, key, value):
            self.data[key] = value
            self.count += 1

        def delete(self, key):
            found = self.data.pop(key, None) is not None
            self.count -= found
            return found

        def __len__(self):
            return self.count


    class StaleAfterDelete(GoodStore):
        def __init__(self):
            super().__init__()
            self.cache = {}

        def put(self, key, value):
            self.data[key] = self.cache[key] = value

        def get(self, key):
            return self.cache.get(key, self.data.get(key))


    class LosesAKeyWhenItGrows(GoodStore):
        def put(self, key, value):
            if len(self.data) == 8 and key not in self.data:
                self.data = dict(list(self.data.items())[1:])  # the resize drops the oldest key
            self.data[key] = value

    def catches(make_store):
        try:
            check_store(make_store)
        except Exception:
            return True
        return False

    assert catches(CrashesOnMissingDelete), "check_store didn't catch a store that raises KeyError when deleting a missing key: delete keys that may not be there"
    assert catches(CountsOverwrites), "check_store didn't catch a store whose len counts overwrites: put the same key twice and compare len with the model"


@case('Catches a stale value after delete')
def test_catches_a_stale_value_after_delete():
    class GoodStore:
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


    class CrashesOnMissingDelete(GoodStore):
        def delete(self, key):
            del self.data[key]
            return True


    class CountsOverwrites(GoodStore):
        def __init__(self):
            super().__init__()
            self.count = 0

        def put(self, key, value):
            self.data[key] = value
            self.count += 1

        def delete(self, key):
            found = self.data.pop(key, None) is not None
            self.count -= found
            return found

        def __len__(self):
            return self.count


    class StaleAfterDelete(GoodStore):
        def __init__(self):
            super().__init__()
            self.cache = {}

        def put(self, key, value):
            self.data[key] = self.cache[key] = value

        def get(self, key):
            return self.cache.get(key, self.data.get(key))


    class LosesAKeyWhenItGrows(GoodStore):
        def put(self, key, value):
            if len(self.data) == 8 and key not in self.data:
                self.data = dict(list(self.data.items())[1:])  # the resize drops the oldest key
            self.data[key] = value

    def catches(make_store):
        try:
            check_store(make_store)
        except Exception:
            return True
        return False

    assert catches(StaleAfterDelete), "check_store didn't catch a store that returns the old value after a delete: compare get with the model after every step, using a small set of keys"


@case('Catches a key lost when the store grows')
def test_catches_a_key_lost_when_the_store_grows():
    class GoodStore:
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


    class CrashesOnMissingDelete(GoodStore):
        def delete(self, key):
            del self.data[key]
            return True


    class CountsOverwrites(GoodStore):
        def __init__(self):
            super().__init__()
            self.count = 0

        def put(self, key, value):
            self.data[key] = value
            self.count += 1

        def delete(self, key):
            found = self.data.pop(key, None) is not None
            self.count -= found
            return found

        def __len__(self):
            return self.count


    class StaleAfterDelete(GoodStore):
        def __init__(self):
            super().__init__()
            self.cache = {}

        def put(self, key, value):
            self.data[key] = self.cache[key] = value

        def get(self, key):
            return self.cache.get(key, self.data.get(key))


    class LosesAKeyWhenItGrows(GoodStore):
        def put(self, key, value):
            if len(self.data) == 8 and key not in self.data:
                self.data = dict(list(self.data.items())[1:])  # the resize drops the oldest key
            self.data[key] = value

    def catches(make_store):
        try:
            check_store(make_store)
        except Exception:
            return True
        return False

    assert catches(LosesAKeyWhenItGrows), "check_store didn't catch a store that loses its oldest key when it grows past 8 items: use enough keys and long enough sequences to get there, and check every key"
