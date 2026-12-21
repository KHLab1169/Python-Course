import random


def check_store(make_store):
    store = make_store()
    store.put("a", 1)
    assert store.get("a") == 1
