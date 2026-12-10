import base64, hashlib, hmac, json

def b64(data):
    return base64.urlsafe_b64encode(data).decode().rstrip("=")

secret = b"server-only-secret"
body = b64(json.dumps({"sub": "user-42", "role": "staff", "exp": 1767225600}).encode())
signature = b64(hmac.new(secret, body.encode(), hashlib.sha256).digest())
token = body + "." + signature
print("token has", token.count(".") + 1, "parts, and the body is only encoded, not secret:")
print(" ", base64.urlsafe_b64decode(body + "=" * (-len(body) % 4)).decode())

forged_body = b64(json.dumps({"sub": "user-42", "role": "admin", "exp": 1767225600}).encode())
expected = b64(hmac.new(secret, forged_body.encode(), hashlib.sha256).digest())
print("forged body with the old signature accepted?", hmac.compare_digest(signature, expected))