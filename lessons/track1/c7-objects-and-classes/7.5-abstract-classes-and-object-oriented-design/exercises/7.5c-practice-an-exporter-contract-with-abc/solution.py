from abc import ABC, abstractmethod


class Exporter(ABC):
    @abstractmethod
    def export(self, rows):
        """Return rows (a list of dicts) as text."""


class CsvExporter(Exporter):
    def export(self, rows):
        if not rows:
            return ""
        keys = list(rows[0])
        lines = [",".join(keys)] + [",".join(str(r[k]) for k in keys) for r in rows]
        return "\n".join(lines)


class LinesExporter(Exporter):
    def export(self, rows):
        return "\n".join(";".join(f"{k}={v}" for k, v in r.items()) for r in rows)
