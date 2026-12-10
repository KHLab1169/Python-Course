class HTMLHandler:
    def start(self, kind):
        self.call("start_", kind)

    def end(self, kind):
        self.call("end_", kind)

    def call(self, prefix, kind):
        method = getattr(self, prefix + kind, None)
        if callable(method):
            method()
        else:
            print(f"  (no {prefix}{kind}, ignored)")

    def start_paragraph(self): print("<p>", end="")
    def end_paragraph(self): print("</p>")
    def start_heading(self): print("<h2>", end="")
    def end_heading(self): print("</h2>")

h = HTMLHandler()
for kind, text in [("heading", "Menu"), ("paragraph", "Tea and cake."), ("quote", "Delicious!")]:
    h.start(kind)
    print(text, end="")
    h.end(kind)
print()