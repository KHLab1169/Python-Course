import logging
import sys

logging.basicConfig(stream=sys.stdout, level=logging.INFO,
                    format="%(levelname)-8s %(message)s")

logging.debug("Water temperature is 96 degrees")   # below INFO: not shown
logging.info("Brewing started")
logging.warning("Water is very hot")
logging.error("The teapot is empty")
