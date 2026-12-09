import logging
from pathlib import Path

logging.basicConfig(filename="app.log", level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s", datefmt="%H:%M:%S")
log = logging.getLogger(__name__)

for text in ["12", "seven"]:
    try:
        cups = int(text)
        log.info("ordered %d cups", cups)
    except ValueError:
        log.exception("could not read %r as a number", text)

logging.shutdown()
for line in Path("app.log").read_text().splitlines():
    print(line[9:] if line[:2].isdigit() else line)