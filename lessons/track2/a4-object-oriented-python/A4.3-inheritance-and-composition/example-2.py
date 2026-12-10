import json

class CsvExporter:
    def export(self, rows):
        return "\n".join(",".join(str(v) for v in row.values()) for row in rows)

class JsonExporter:
    def export(self, rows):
        return json.dumps(rows)

class Report:
    def __init__(self, title, exporter):
        self.title, self.exporter = title, exporter
        self.rows = []
    def add(self, **row):
        self.rows.append(row)
    def render(self):
        return f"{self.title}\n{self.exporter.export(self.rows)}"

report = Report("Sales", CsvExporter())
report.add(item="tea", qty=3)
report.add(item="cake", qty=1)
print(report.render())
report.exporter = JsonExporter()
print(report.render())