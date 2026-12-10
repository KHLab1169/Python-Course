class Exporter:
    def export(self, rows):
        raise NotImplementedError
class CsvExporter(Exporter):
    def export(self, rows):
        if not rows:
            return ""
        keys = list(rows[0])
        return "\n".join([",".join(keys)] + [",".join(str(r[k]) for k in keys) for r in rows])
class LinesExporter(Exporter):
    def export(self, rows):
        return "\n".join(";".join(f"{k}={v}" for k, v in r.items()) for r in rows)
