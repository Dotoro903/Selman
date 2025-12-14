#!/usr/bin/env python3

import sys
from typing import TYPE_CHECKING, Protocol


from selman import ansi_control
from selman.component import TextStyle
from selman.position import Position

class Renderable(Protocol):
    object_relative_position: Position
    content: str
    content_style: TextStyle

def render_component(target_object: Renderable):
    ansi_control.set_cursor_location(target_object.object_relative_position)
    sys.stdout.write(target_object.content)
