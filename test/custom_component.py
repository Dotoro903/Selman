#!/usr/bin/env python3

from selman.component import SelmanComponent
from selman.component import TextStyle


class CustomComponent(SelmanComponent):

    def __init__(
        self,
        object_name: str,
        content: str | None = None,
        content_style: TextStyle | None = None,
        focus_style: TextStyle | None = None,
        is_focused: bool = False,
        is_visible: bool = True,
    ) -> None:
        super().__init__(object_name, content, content_style, is_visible)
        self.focus_style: TextStyle | None = focus_style

        self._is_focused: bool = is_focused

    @property
    def is_focused(self):
        return self._is_focused

    @is_focused.setter
    def is_focused(self, value: bool):
        self._is_focused = value


