# scores.py, after replacing print() with logging.
#
# Before, the function was full of lines like:
#     print("DEBUG average called")
#     print("Bad score:", s)
#     print("ERROR no scores")
# which had to be deleted or commented out before sharing the program.
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
log = logging.getLogger(__name__)      # a logger named after this module

def average(scores):
    log.debug("average() called with %d scores", len(scores))   # detail for debugging
    valid = []
    for s in scores:
        try:
            valid.append(float(s))
        except ValueError:
            log.warning("Skipping bad score %r", s)            # unusual, but we carry on
    if not valid:
        log.error("No valid scores at all")                   # something is really wrong
        return None
    result = sum(valid) / len(valid)
    log.info("Average of %d scores is %.1f", len(valid), result)
    return result

if __name__ == "__main__":
    average(["90", "75", "abc", "88"])
    average(["x"])

# Output (log messages go to the error stream, shown in the terminal):
# WARNING: Skipping bad score 'abc'
# INFO: Average of 3 scores is 84.3
# WARNING: Skipping bad score 'x'
# ERROR: No valid scores at all
# The DEBUG line appears only after changing level=logging.INFO to level=logging.DEBUG.
