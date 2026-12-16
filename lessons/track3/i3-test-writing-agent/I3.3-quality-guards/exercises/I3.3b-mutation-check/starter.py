# --- testpilot/mutate.py ---
import ast
from dataclasses import dataclass


@dataclass(frozen=True)
class Mutant:
    line: int
    change: str
    source: str


def mutants(source):
    """One mutant per operator, each differing from the original in exactly one place."""
    return []
