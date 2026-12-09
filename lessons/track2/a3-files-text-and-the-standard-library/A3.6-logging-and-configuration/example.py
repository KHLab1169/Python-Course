import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)-8s %(name)s: %(message)s",
    stream=sys.stdout,
)
log = logging.getLogger("inventory")
db_log = logging.getLogger("inventory.db")    # child of "inventory"

log.debug("hidden, because DEBUG is below INFO")
log.info("loaded %d items", 3)                # lazy %-formatting
log.warning("low stock for %s", "tea")
db_log.error("query took %.1f s", 2.4)

logging.getLogger("inventory.db").setLevel(logging.CRITICAL)
db_log.error("now silenced")
log.info("done")