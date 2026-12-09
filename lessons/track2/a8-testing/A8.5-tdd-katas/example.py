# test_fizzbuzz.py -- one red-green-refactor cycle per test, written in this order.
# Cycle 1: test_plain_number fails (no function yet). Write: return str(n).
# Cycle 2: test_multiple_of_3 fails. Add the % 3 case.
# Cycle 3: test_multiple_of_5 fails. Add the % 5 case.
# Cycle 4: test_multiple_of_15 fails (returns "Fizz"). Check 15 first.
# Refactor: tests stay green while the body is tidied into the version below.


def fizzbuzz(n: int) -> str:
    word = ("Fizz" if n % 3 == 0 else "") + ("Buzz" if n % 5 == 0 else "")
    return word or str(n)


def test_plain_number():
    assert fizzbuzz(1) == "1"


def test_multiple_of_3():
    assert fizzbuzz(9) == "Fizz"


def test_multiple_of_5():
    assert fizzbuzz(10) == "Buzz"


def test_multiple_of_15():
    assert fizzbuzz(30) == "FizzBuzz"