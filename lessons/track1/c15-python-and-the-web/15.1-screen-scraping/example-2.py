from bs4 import BeautifulSoup

html = """
<table class="prices">
  <tr><th>Tea</th><th>Price</th></tr>
  <tr><td>Sencha</td><td>12.50</td></tr>
  <tr><td>Assam</td><td>9.00</td></tr>
  <tr><td>Rooibos</td><td>7.25</td></tr>
</table>
"""

soup = BeautifulSoup(html, "html.parser")
rows = soup.select("table.prices tr")[1:]           # skip the header row
prices = {r.find_all("td")[0].get_text(): float(r.find_all("td")[1].get_text()) for r in rows}
print(prices)
print("cheapest:", min(prices, key=prices.get))
print([th.get_text() for th in soup.find_all("th")])