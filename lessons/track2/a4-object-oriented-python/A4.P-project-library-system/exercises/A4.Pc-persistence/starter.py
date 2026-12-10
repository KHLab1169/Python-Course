import json
from dataclasses import asdict, dataclass, field
from datetime import date, timedelta
from pathlib import Path


class LibraryError(Exception):
    pass


# Book, Member, Loan, Library as before, plus Library.save(path) and Library.load(path)
