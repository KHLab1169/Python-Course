from abc import ABC, abstractmethod

class Notifier(ABC):
    def __init__(self, recipient):
        self.recipient = recipient
    def send(self, message):
        return f"{type(self).__name__} -> {self.recipient}: {self.format(message)}"
    @abstractmethod
    def format(self, message): ...

class Email(Notifier):
    def __init__(self, recipient, subject):
        super().__init__(recipient)
        self.subject = subject
    def format(self, message):
        return f"[{self.subject}] {message}"

class UrgentEmail(Email):
    def format(self, message):
        return super().format(message.upper() + "!")

print(Email("ada@example.com", "Hi").send("lunch at noon"))
print(UrgentEmail("ops@example.com", "Alert").send("disk full"))
print([c.__name__ for c in UrgentEmail.__mro__])

class Sms(Notifier):
    pass
try:
    Sms("555-0100")
except TypeError as error:
    print("TypeError:", error)