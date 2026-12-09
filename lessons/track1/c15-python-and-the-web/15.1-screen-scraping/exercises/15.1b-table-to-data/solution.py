# Turn a small HTML table into a list of dictionaries.
from html.parser import HTMLParser

class TableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []          # one list of cell texts per <tr>
        self.in_cell = False

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.rows.append([])            # a new, empty row
        elif tag in ("td", "th"):
            self.in_cell = True
            self.rows[-1].append("")        # a new, empty cell in the current row

    def handle_endtag(self, tag):
        if tag in ("td", "th"):
            self.in_cell = False

    def handle_data(self, data):
        if self.in_cell:
            self.rows[-1][-1] += data.strip()   # add the text to the current cell

TABLE = """
<table>
  <tr><th>Tea</th><th>Origin</th><th>Price</th></tr>
  <tr><td>Sencha</td><td>Japan</td><td>12.50</td></tr>
  <tr><td>Assam</td><td>India</td><td>9.00</td></tr>
  <tr><td>Rooibos</td><td>South Africa</td><td>7.25</td></tr>
</table>
"""

parser = TableParser()
parser.feed(TABLE)

headers = parser.rows[0]                       # the first row holds the column names
records = [dict(zip(headers, row)) for row in parser.rows[1:]]

for record in records:
    print(record)
print("Cheapest:", min(records, key=lambda r: float(r["Price"]))["Tea"])
