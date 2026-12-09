class Database:
    def __init__(self):
        self.rows, self.reads = {"ada": {"shifts": 3}}, 0
    def get(self, key):
        self.reads += 1
        return self.rows.get(key)
    def put(self, key, value):
        self.rows[key] = value

db, cache = Database(), {}

def get_profile(user):
    if user in cache:
        return cache[user]
    value = db.get(user)            # miss: read the database, then remember the answer
    cache[user] = value
    return value

def update_profile(user, value):
    db.put(user, value)
    cache.pop(user, None)           # invalidate, so the next read fetches the new value

for _ in range(100):
    get_profile("ada")
print("100 reads, database reads:", db.reads)
update_profile("ada", {"shifts": 4})
print("after an update:", get_profile("ada"), "database reads:", db.reads)