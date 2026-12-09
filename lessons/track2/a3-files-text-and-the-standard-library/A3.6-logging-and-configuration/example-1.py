import io
import logging
import sys

root = logging.getLogger("shop")
root.setLevel(logging.DEBUG)

console = logging.StreamHandler(sys.stdout)
console.setLevel(logging.WARNING)
console.setFormatter(logging.Formatter("CONSOLE %(levelname)s %(name)s: %(message)s"))
root.addHandler(console)

stream = io.StringIO()                   # stands in for a log file
memory = logging.StreamHandler(stream)
memory.setLevel(logging.DEBUG)
memory.setFormatter(logging.Formatter("FILE    %(levelname)-7s %(name)s: %(message)s"))
root.addHandler(memory)

db = logging.getLogger("shop.db")
db.debug("connected in %d ms", 12)
db.warning("slow query: %.1f s", 2.4)
logging.getLogger("shop.cart").info("3 items")
print(stream.getvalue(), end="")