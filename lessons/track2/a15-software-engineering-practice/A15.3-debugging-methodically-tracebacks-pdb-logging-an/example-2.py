import logging, sys

logging.basicConfig(level=logging.INFO, stream=sys.stdout, format="%(levelname)-7s %(name)s: %(message)s")
log = logging.getLogger("importer")

def load(rows):
    good = []
    for n, row in enumerate(rows, 1):
        log.debug("row %d raw value %r", n, row)
        try:
            good.append(int(row))
        except ValueError:
            log.warning("row %d skipped: %r is not a number", n, row)
    log.info("loaded %d of %d rows", len(good), len(rows))
    return good

print(load(["4", "x7", "12"]))
logging.getLogger("importer").setLevel(logging.DEBUG)
print(load(["9"]))