class Rule:
    kind = None
    def condition(self, block):
        return False

class HeadingRule(Rule):
    kind = "heading"
    def condition(self, block):
        return len(block) < 40 and not block.endswith((".", ":", "!", "?"))

class ListItemRule(Rule):
    kind = "item"
    def condition(self, block):
        return block.startswith("- ")

class ParagraphRule(Rule):
    kind = "paragraph"
    def condition(self, block):
        return True

class MarkdownHandler:
    def write(self, kind, block):
        prefix = {"heading": "## ", "item": "* ", "paragraph": ""}[kind]
        print(prefix + block.removeprefix("- "))

rules = [ListItemRule(), HeadingRule(), ParagraphRule()]
handler = MarkdownHandler()
for block in ["Opening hours", "We are open every day from 8 until 6.", "- Saturday: 9 to 5"]:
    rule = next(r for r in rules if r.condition(block))
    handler.write(rule.kind, block)