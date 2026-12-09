# A module is a namespace. Its public names are the ones without a leading
# underscore, and __all__ makes the public list explicit.
import types

utilz = types.ModuleType("utilz", "Small helpers.")
exec("""
__all__ = ["chunked"]

def chunked(items, size):
    "Yield lists of up to size items."
    batch = []
    for item in items:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch

def _private_helper():
    pass
""", utilz.__dict__)

print(utilz.__all__)
print(list(utilz.chunked(range(7), 3)))
print(utilz.chunked.__doc__)
