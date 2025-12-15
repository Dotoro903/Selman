#!/usr/bin/env python3

from typing import Any, Callable
import sys
import asyncio
import os


class EventListener:

    def __init__(self) -> None:
        self.key_bindings: dict[bytes, Callable[..., Any]] = {}

    def add_key_binding(self, key: bytes, callback: Callable[..., Any]) -> None:
        self.key_bindings[key] = callback

    def listen_key_events(self) -> None:
        key = os.read(sys.stdin.fileno(), 1)
        if key in self.key_bindings:
            self.key_bindings[key]()
