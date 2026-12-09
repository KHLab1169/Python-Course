from datetime import datetime
from unittest.mock import patch
import sys, types

clock = types.ModuleType("clock")
clock.now = datetime.now
sys.modules["clock"] = clock
shop = types.ModuleType("shop")
exec("from clock import now\ndef greeting():\n    return 'Good morning' if now().hour < 12 else 'Good afternoon'", shop.__dict__)

with patch("clock.now", return_value=datetime(2026, 11, 20, 9)):
    print("patched clock.now:", shop.greeting() in ("Good morning", "Good afternoon"), "- shop kept its own reference")
with patch.object(shop, "now", return_value=datetime(2026, 11, 20, 9)):
    print("patched shop.now:", shop.greeting())

def greeting(now=datetime.now):
    return "Good morning" if now().hour < 12 else "Good afternoon"

print("injected:", greeting(lambda: datetime(2026, 11, 20, 15)), "| real clock still default:", greeting.__defaults__[0] == datetime.now)