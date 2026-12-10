import subprocess
import sys
from pathlib import Path

Path("orders.py").write_text("from customers import Customer\nclass Order:\n    pass\n")
Path("customers.py").write_text("from orders import Order\nclass Customer:\n    pass\n")
result = subprocess.run([sys.executable, "-c", "import orders"], capture_output=True, text=True)
print(result.stderr.strip().splitlines()[-1].split(" (")[0])

Path("models.py").write_text("class Order:\n    pass\nclass Customer:\n    pass\n")
Path("orders.py").write_text("from models import Order\n")
Path("customers.py").write_text("from models import Customer\n")
result = subprocess.run([sys.executable, "-c", "import orders, customers; print('both import fine')"], capture_output=True, text=True)
print(result.stdout.strip())