class Buffer:
    def __init__(self):
        self.text = ""
        self._undo = []
        self._redo = []

    def _change(self, new_text):
        self._undo.append(self.text)
        self._redo.clear()
        self.text = new_text

    def type(self, s):
        self._change(self.text + s)

    def delete(self, n):
        self._change(self.text[:-n])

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
