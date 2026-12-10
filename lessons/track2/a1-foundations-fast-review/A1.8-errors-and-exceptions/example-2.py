class InsufficientFunds(Exception):
    def __init__(self, balance, amount):
        super().__init__(f"cannot withdraw {amount}, balance is {balance}")
        self.shortfall = amount - balance

class ConfigError(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFunds(balance, amount)
    return balance - amount

try:
    withdraw(50, 80)
except InsufficientFunds as error:
    print(f"{error} (short by {error.shortfall})")

def load_port(settings):
    try:
        return int(settings["port"])
    except (KeyError, ValueError) as error:
        raise ConfigError("port must be a whole number") from error

try:
    load_port({"port": "eighty"})
except ConfigError as error:
    print(f"ConfigError: {error} | caused by {error.__cause__!r}")