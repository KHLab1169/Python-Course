import hashlib, hmac, os, time

password = "correct horse"
print("plain sha256, same every time:", hashlib.sha256(password.encode()).hexdigest()[:16],
      hashlib.sha256(password.encode()).hexdigest()[:16])

salt_a, salt_b = os.urandom(16), os.urandom(16)
a = hashlib.pbkdf2_hmac("sha256", password.encode(), salt_a, 100_000)
b = hashlib.pbkdf2_hmac("sha256", password.encode(), salt_b, 100_000)
print("salted: two users with the same password get equal hashes?", a == b)

start = time.perf_counter()
hashlib.sha256(password.encode()).digest()
fast = time.perf_counter() - start
start = time.perf_counter()
hashlib.pbkdf2_hmac("sha256", password.encode(), salt_a, 100_000)
slow = time.perf_counter() - start
print("one slow hash costs an attacker far more per guess:", slow > fast * 100)

again = hashlib.pbkdf2_hmac("sha256", b"correct horse", salt_a, 100_000)
print("login check:", hmac.compare_digest(a, again), hmac.compare_digest(a, b))
