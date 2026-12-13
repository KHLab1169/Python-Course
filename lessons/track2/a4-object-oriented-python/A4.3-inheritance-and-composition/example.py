class Notifier:
    def __init__(self, recipient):
        self.recipient = recipient

    def send(self, message):
        return f"[{type(self).__name__}] {self.format(message)}"

    def format(self, message):
        return f"to {self.recipient}: {message}"


class EmailNotifier(Notifier):
    def __init__(self, recipient, subject):
        super().__init__(recipient)              # let the parent set up its part
        self.subject = subject

    def format(self, message):                   # extend, don't copy
        return f"{super().format(message)} (subject: {self.subject})"


class SMSNotifier(Notifier):
    def format(self, message):
        return super().format(message[:20])


for n in [EmailNotifier("noor@example.com", "Build"), SMSNotifier("+15145550199")]:
    print(n.send("The nightly build passed all 412 tests"))
print([cls.__name__ for cls in EmailNotifier.__mro__])
print(isinstance(SMSNotifier("x"), Notifier))