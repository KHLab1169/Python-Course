# Send log messages to a file, with the time and level on each line.
import logging

logging.basicConfig(
    filename="app.log",                              # write to this file instead of the screen
    level=logging.DEBUG,                             # keep everything in the file
    format="%(asctime)s %(levelname)-8s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

logging.info("Program started")
for step in range(1, 4):
    logging.debug("Working on step %d", step)
logging.warning("Disk almost full (pretend)")
logging.info("Program finished")

with open("app.log") as log_file:                     # show what was written
    print(log_file.read(), end="")

# Output (your times will differ):
# 2026-10-31 09:38:43 INFO     Program started
# 2026-10-31 09:38:43 DEBUG    Working on step 1
# 2026-10-31 09:38:43 DEBUG    Working on step 2
# 2026-10-31 09:38:43 DEBUG    Working on step 3
# 2026-10-31 09:38:43 WARNING  Disk almost full (pretend)
# 2026-10-31 09:38:43 INFO     Program finished
