#!/usr/bin/env python3

from dataclasses import dataclass
from selman import ansi_control

@dataclass
class Position:
    def __init__(self, row: int = 0, col: int = 0) -> None:
        self.row: int = row
        self.col: int = col
        self.is_relative_position: bool = True

home = Position(0, 0)
