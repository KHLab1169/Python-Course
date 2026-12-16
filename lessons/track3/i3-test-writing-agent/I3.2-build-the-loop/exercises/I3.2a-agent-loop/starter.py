# --- testpilot/agent.py ---
class TestAgent:
    __test__ = False  # tell pytest this is not a test class

    def __init__(self, model, toolbox, module, target=90.0, max_steps=12, token_budget=200_000):
        self.model, self.toolbox, self.module = model, toolbox, module
        self.target, self.max_steps, self.token_budget = target, max_steps, token_budget

    def run(self):
        messages = [{"role": "user", "content": f"Write tests for {self.module}.py."}]
        reply = self.model.chat("You write pytest tests.", messages, self.toolbox.schemas)
