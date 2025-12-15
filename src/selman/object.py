#!/usr/bin/env python3

from abc import abstractmethod
from selman.position import Position
from selman.renderer import Renderable

class SelmanObject:

    def __init__(
        self, object_name: str, is_visible: bool = True, object_relatvie_position: Position | None = None
    ) -> None:
        self.object_name: str = object_name
        self.is_visible: bool = is_visible

        if object_relatvie_position is None:
            object_relatvie_position = Position(0, 0)
        self._object_relative_position: Position = object_relatvie_position

    def set_visibility(self, is_visible: bool) -> None:
        self.is_visible = is_visible

    @abstractmethod
    def render(self) -> None:
        raise NotImplementedError("render() must be overrided")

    @property
    def object_relative_position(self) -> Position:
        return self._object_relative_position

