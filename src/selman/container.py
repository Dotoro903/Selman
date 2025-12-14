#!/usr/bin/env python3

from selman.object import SelmanObject
from selman.position import Position
from selman import ansi_control, position

class SelmanContainer(SelmanObject):

    def __init__(
        self,
        object_name: str,
        objects_list: list[SelmanObject],
        is_visible: bool = True,
        object_position: Position | None = None
    ) -> None:
        super().__init__(object_name, is_visible, object_position)
        self.objects_list: list[SelmanObject] = objects_list[:]

    def render(self) -> None:
        for t in self.objects_list:
            t.render()
