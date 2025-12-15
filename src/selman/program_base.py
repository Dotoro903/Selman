#!/usr/bin/env python3
import sys
import termios
import tty
import asyncio

from selman import ansi_control
from selman.object import SelmanObject
from selman.events import EventListener
from selman.position import Position


class SelmanProgramBase:

    def __init__(self, objects_list: list[SelmanObject] | None = None) -> None:
        self.objects_list = []
        if objects_list is not None:
            self.objects_list: list[SelmanObject] = objects_list

        self.__fd = sys.stdin.fileno()
        self.__old = termios.tcgetattr(self.__fd)

        self._initial_cursor_position: Position

        self.event_listener = EventListener()
        self.exit_event = asyncio.Event()

    def run(self) -> None:
        try:
            self.initialize()
            self.render_all()
            self.is_running = True

            asyncio.run(self._async_main())

        finally:
            self._terminate()

    async def _async_main(self):
        loop = asyncio.get_running_loop()
        loop.add_reader(self.__fd, self.event_listener.listen_key_events)
        async with asyncio.TaskGroup() as tg:
            tg.create_task(self.main_stream())
            # tg.create_task(self.event_listener.listen_key_events())

        await self.exit_event.wait()

    async def main_stream(self):
        pass

    def initialize(self) -> None:
        tty.setraw(self.__fd)
        tty.setcbreak(self.__fd)

        ansi_control.set_cursor_visibility(False)
        ansi_control.enable_autowrap(False)

        self._initial_cursor_position = ansi_control.get_cursor_location()

    def _terminate(self):
        termios.tcsetattr(self.__fd, termios.TCSADRAIN, self.__old)

        ansi_control.set_cursor_visibility(True)
        ansi_control.enable_autowrap(True)
        print()

    def render_all(self):
        for t in self.objects_list:
            t.render()

        sys.stdout.flush()

    def add_object(self, target: SelmanObject):
        self.objects_list.append(target)

    @property
    def initial_cursor_position(self):
        return self._initial_cursor_position

