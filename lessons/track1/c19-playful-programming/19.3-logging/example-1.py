import logging
import sys

logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)-8s %(name)s: %(message)s")
log = logging.getLogger("teatimer")

def brew(kind, minutes):
    log.debug("brew() called with %r, %r", kind, minutes)
    if minutes > 8:
        log.warning("%d minutes is very long for %s tea", minutes, kind)
    log.info("brewing %s for %d minutes", kind, minutes)

brew("green", 2)
brew("black", 12)

log.setLevel(logging.DEBUG)
brew("oolong", 3)