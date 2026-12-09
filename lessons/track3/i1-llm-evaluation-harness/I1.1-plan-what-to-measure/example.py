from typing import Protocol

class LLMClient(Protocol):
    """Anything with this method can be evaluated: a real model or a fake."""
    def complete(self, messages: list[dict[str, str]], *, system: str = "") -> str: ...

class EchoModel:
    def complete(self, messages: list[dict[str, str]], *, system: str = "") -> str:
        return f"You said: {messages[-1]['content']}"

class CannedModel:
    def __init__(self, reply: str) -> None:
        self.reply = reply
    def complete(self, messages: list[dict[str, str]], *, system: str = "") -> str:
        return self.reply

def ask(llm: LLMClient, question: str) -> str:
    return llm.complete([{"role": "user", "content": question}], system="Be brief.")

for model in (EchoModel(), CannedModel("30 days.")):
    print(type(model).__name__, "->", ask(model, "How long is the return window?"))