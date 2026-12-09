class Buffer:
    """Editor text with undo and redo."""

    def __init__(self):
        self.text = ""
        self._undo = []
        self._redo = []

    def _change(self, new_text):
        self._undo.append(self.text)
        self._redo.clear()  # a new change makes the old future unreachable
        self.text = new_text

    def type(self, s):
        self._change(self.text + s)

    def delete(self, n):
        self._change(self.text[: max(len(self.text) - n, 0)])

    def undo(self):
        if not self._undo:
            return False
        self._redo.append(self.text)
        self.text = self._undo.pop()
        return True

    def redo(self):
        if not self._redo:
            return False
        self._undo.append(self.text)
        self.text = self._redo.pop()
        return True
