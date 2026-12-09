EXIT_SECRETS = 1
EXIT_DEPS = 2

def combine(secrets_found: bool, deps_found: bool) -> int:
    code = 0
    if secrets_found:
        code |= EXIT_SECRETS
    if deps_found:
        code |= EXIT_DEPS
    return code

for s in (False, True):
    for d in (False, True):
        code = combine(s, d)
        print(f"secrets={s!s:<5} deps={d!s:<5} -> exit {code}"
              f"  (secrets bit {bool(code & EXIT_SECRETS)}, deps bit {bool(code & EXIT_DEPS)})")