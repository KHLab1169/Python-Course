# --- testpilot/costlog.py ---
class RunLog:
    def __init__(self, model, path=None, prices=None):
        self.model, self.path, self.prices = model, path, prices

    def on_step(self, step, reply):
        """Callback for TestAgent(on_step=...)."""

    def cost(self):
        return 0.0
