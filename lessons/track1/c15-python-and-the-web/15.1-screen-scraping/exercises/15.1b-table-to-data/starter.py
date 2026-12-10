from html.parser import HTMLParser

TABLE = """
<table>
  <tr><th>Tea</th><th>Origin</th><th>Price</th></tr>
  <tr><td>Sencha</td><td>Japan</td><td>12.50</td></tr>
  <tr><td>Assam</td><td>India</td><td>9.00</td></tr>
</table>
"""

# Parse TABLE into a list of dictionaries, one per row, using the header row as the keys.
