from dataclasses import dataclass

@dataclass
class Item:
    title: str
    source: str

class ListSource:
    def __init__(self, name, titles):
        self.name, self.titles = name, titles
    def get_items(self):
        return [Item(t, self.name) for t in self.titles]

class Terminal:
    def receive_items(self, items):
        for i in items:
            print(f"[{i.source}] {i.title}")

class HTMLPage:
    def __init__(self):
        self.html = ""
    def receive_items(self, items):
        self.html = "<ul>" + "".join(f"<li>{i.title}</li>" for i in items) + "</ul>"

class Agent:
    def __init__(self):
        self.sources, self.destinations = [], []
    def distribute(self, keyword=None):
        items = [i for s in self.sources for i in s.get_items()]
        if keyword:
            items = [i for i in items if keyword.lower() in i.title.lower()]
        for d in self.destinations:
            d.receive_items(items)

agent = Agent()
agent.sources += [ListSource("Tea Times", ["Green tea arrives", "Scone contest"]), ListSource("Kitchen", ["Tea kettles on sale"])]
page = HTMLPage()
agent.destinations += [Terminal(), page]
agent.distribute(keyword="tea")
print(page.html)