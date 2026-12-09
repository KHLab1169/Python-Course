# Examples for A15.2

## Worked example: Why passwords are salted and hashed slowly

A fast, unsalted hash lets an attacker who steals the table try billions of guesses a second and crack every copy of a common password at once. A random salt per user makes equal passwords look different, and a deliberately slow function (PBKDF2 here; Argon2 or scrypt in new systems) makes each guess expensive. compare_digest avoids leaking where two values differ through timing.

## Example 1: The same password, three ways to store it

With fast unsalted hashes, one guess of a common password reveals every user who chose it, and guesses cost almost nothing. With a salt per user and a slow function, the attacker must attack each user separately at thousands of times the cost per guess. This is why breaches of properly hashed passwords are far less damaging.

## Example 2: What is inside a signed token

Anyone can read a token's body, so never put secrets in it. What they cannot do is change it: promoting themselves to admin changes the body, and without the server's key they cannot produce the matching signature. A real JWT adds a header naming the algorithm, and libraries such as PyJWT check the signature, expiry and audience for you.
