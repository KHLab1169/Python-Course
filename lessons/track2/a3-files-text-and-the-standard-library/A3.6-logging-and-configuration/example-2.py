import logging
import logging.config
import os
import sys

def setup_logging(environ):
    level = environ.get("LOG_LEVEL", "INFO").upper()
    if level not in {"DEBUG", "INFO", "WARNING", "ERROR"}:
        print(f"unknown LOG_LEVEL {level!r}, using INFO", file=sys.stdout)
        level = "INFO"
    logging.config.dictConfig({
        "version": 1,
        "formatters": {"short": {"format": "%(levelname)s %(name)s: %(message)s"}},
        "handlers": {"out": {"class": "logging.StreamHandler", "stream": "ext://sys.stdout", "formatter": "short"}},
        "root": {"level": level, "handlers": ["out"]},
        "disable_existing_loggers": False,
    })

log = logging.getLogger("app")
for env in [{}, {"LOG_LEVEL": "debug"}, {"LOG_LEVEL": "loud"}]:
    print(f"-- LOG_LEVEL={env.get('LOG_LEVEL', '(unset)')}")
    setup_logging(env)
    log.debug("details")
    log.info("started")
print("this run's real LOG_LEVEL:", os.environ.get("LOG_LEVEL", "(unset)"))