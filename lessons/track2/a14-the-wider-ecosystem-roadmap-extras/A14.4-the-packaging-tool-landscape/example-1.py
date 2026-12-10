import re

def normalize(name):
    return re.sub(r"[-_.]+", "-", name).lower()

declared = ["Django_REST.framework>=3.15", "PyYAML", "typing_extensions; python_version<'3.11'"]
locked = {"django-rest-framework": "3.15.2", "pyyaml": "6.0.2", "typing-extensions": "4.12.2", "sqlparse": "0.5.1"}

names = [normalize(re.match(r"[A-Za-z0-9._-]+", d).group()) for d in declared]
for n in names:
    print(f"{n:24} locked at {locked.get(n, 'MISSING')}")
print("only in the lock file (indirect):", sorted(set(locked) - set(names)))