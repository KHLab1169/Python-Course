from unittest.mock import Mock


def send_welcome(user, mailer):
    if not user.get("email"):
        return False
    mailer.send(to=user["email"], subject="Welcome", body=f"Hi {user['name']}!")
    return True


mailer = Mock()  # records every call made on it
assert send_welcome({"name": "Ana", "email": "ana@example.com"}, mailer) is True
mailer.send.assert_called_once_with(
    to="ana@example.com", subject="Welcome", body="Hi Ana!"
)

mailer.reset_mock()
assert send_welcome({"name": "Ben"}, mailer) is False
mailer.send.assert_not_called()

failing = Mock()
failing.send.side_effect = ConnectionError("smtp down")  # make a call raise
try:
    send_welcome({"name": "Cy", "email": "cy@example.com"}, failing)
except ConnectionError as e:
    print("raised:", e)
print("calls recorded:", failing.send.call_count)