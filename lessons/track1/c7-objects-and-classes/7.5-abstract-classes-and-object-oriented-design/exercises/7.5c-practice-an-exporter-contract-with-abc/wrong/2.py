from abc import ABC, abstractmethod
class Exporter(ABC):
    @abstractmethod
    def export(self, rows):
        pass
class CsvExporter(Exporter):
    def export(self, rows):
        keys = list(rows[0])
        return "\n".join([",".join(keys)] + [",".join(str(r[k]) for k in keys) for r in rows])
class LinesExporter(Exporter):
    def export(self, rows):
        return "\n".join(";".join(f"{k}={v}" for k, v in r.items()) for r in rows)
