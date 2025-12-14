#!/usr/bin/env python3

import asyncio
import sys
from selman import ansi_control
from selman.position import Position
from selman.program_base import SelmanProgramBase
from selman.component import SelmanComponent
from selman.object import SelmanObject

pb = SelmanProgramBase()

class Main(SelmanProgramBase):
    def __init__(self, objects_list: list[SelmanObject] | None = None) -> None:
        super().__init__(objects_list)

    def event_exit(self) -> None:
        self.is_running = False
        self.exit_event.set()

    def _initialize_objects(self):
        text = SelmanComponent("default_text", "Hello, World!", object_position=ansi_control.get_cursor_location())
        self.add_object(text)

    def _bind_keys(self):
        self.event_listener.add_key_binding(b"q", self.event_exit)

    def initialize(self) -> None:
        super().initialize()
        self._initialize_objects()
        self._bind_keys()

    async def main_stream(self) -> None:
        pass
