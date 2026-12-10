from typing import Protocol

class LLMClient(Protocol):
    def complete(self, prompt: str) -> str: ...

class FakeModel:
    """Scripted answers, keyed by a phrase in the prompt. Free, instant, offline."""
    def __init__(self, script: dict[str, str], default: str = "I'm not sure."):
        self.script, self.default, self.calls = script, default, []
    def complete(self, prompt: str) -> str:
        self.calls.append(prompt)
        return next((answer for key, answer in self.script.items() if key in prompt.lower()), self.default)

class AnthropicModel:
    """Real provider: only constructed for real evaluation runs."""
    def __init__(self, model: str = "claude-sonnet-5-5"):
        import os
        self.model, self.key = model, os.environ.get("ANTHROPIC_API_KEY")
    def complete(self, prompt: str) -> str:
        raise NotImplementedError("calls the Messages API with self.key; not used in tests")

def answer_all(client: LLMClient, questions: list[str]) -> list[str]:
    return [client.complete(f"Answer briefly using our policy.\nQ: {q}") for q in questions]

fake = FakeModel({"return": "You can return items within 30 days.", "weather": "Sorry, I can't help with that."})
print(answer_all(fake, ["How long do I have to return an item?", "What's the weather tomorrow?", "Do you ship to Mars?"]))
print("prompts recorded:", len(fake.calls))