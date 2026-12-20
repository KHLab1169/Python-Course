import dataclasses
import types
import typing


class ParseError(Exception):
    def __init__(self, errors):
        super().__init__("; ".join(errors))
        self.errors = errors


def from_dict(cls, raw):
    return cls(**raw)
