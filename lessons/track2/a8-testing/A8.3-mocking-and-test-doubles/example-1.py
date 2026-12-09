from unittest.mock import Mock, call

class PaymentDeclined(Exception):
    pass

def checkout(cart_total, gateway, mailer, email):
    try:
        receipt = gateway.charge(amount=cart_total)
    except PaymentDeclined:
        mailer.send(to=email, subject="Payment failed")
        return None
    mailer.send(to=email, subject=f"Receipt {receipt}")
    return receipt

gateway, mailer = Mock(), Mock()
gateway.charge.side_effect = ["R-001", PaymentDeclined("card expired")]

print(checkout(42, gateway, mailer, "ada@example.com"))
print(checkout(99, gateway, mailer, "ben@example.com"))
gateway.charge.assert_any_call(amount=42)
print(gateway.charge.call_count, mailer.send.call_args_list == [
    call(to="ada@example.com", subject="Receipt R-001"),
    call(to="ben@example.com", subject="Payment failed"),
])

strict = Mock(spec=["charge"])
try:
    strict.chrage(10)
except AttributeError as error:
    print("AttributeError:", error)