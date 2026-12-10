import hashlib, os

users = [("ada", "sunshine"), ("grace", "sunshine"), ("linus", "T7#vq-pear-lamp")]

plain = {u: p for u, p in users}
fast = {u: hashlib.sha256(p.encode()).hexdigest()[:12] for u, p in users}
salted = {}
for u, p in users:
    salt = os.urandom(8)
    salted[u] = hashlib.pbkdf2_hmac("sha256", p.encode(), salt, 50_000).hex()[:12]

print("plain text: an attacker reads every password:", plain["ada"])
print("fast hash:  ada and grace share a password, and it shows:", fast["ada"] == fast["grace"])
common = hashlib.sha256(b"sunshine").hexdigest()[:12]
print("            one guess cracks both:", [u for u, h in fast.items() if h == common])
print("salted KDF: equal passwords look different:", salted["ada"] != salted["grace"])