#!/usr/bin/env python3

from dataclasses import dataclass
from selman.position import Position
from selman.object import SelmanObject
from selman import renderer

@dataclass
class TextStyle:
    color: int
    background_color: int


class SelmanComponent(SelmanObject):

    def __init__(
        self,
        object_name: str,
        content: str | None = None,
        content_style: TextStyle | None = None,
        object_position: Position | None = None,
        is_visible: bool = True,
    ) -> None:
        super().__init__(object_name, is_visible, object_position)

        if content is None:
            content = ""
        self.content: str = content
        self.content_style: TextStyle | None = content_style

    def render(self) -> None:
        renderer.render_component(self)

