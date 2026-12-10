from abc import ABC, abstractmethod

class Notifier(ABC):
    @abstractmethod
    def send(self, to, message):
        """Deliver a message."""

    def broadcast(self, people, message):        # shared, concrete behaviour
        return [self.send(p, message) for p in people]

class EmailNotifier(Notifier):
    def send(self, to, message):
        return f"email to {to}: {message}"

class SmsNotifier(Notifier):
    def send(self, to, message):
        return f"sms to {to}: {message[:20]}"

for n in [EmailNotifier(), SmsNotifier()]:
    print(n.broadcast(["Ada", "Ben"], "Your book is ready to collect"))

class Forgetful(Notifier):
    pass

# Forgetful() would stop the program with:
# TypeError: Can't instantiate abstract class Forgetful without an implementation for abstract method 'send'