#!/usr/bin/env python3

import sys

from selman.component import SelmanComponent
import ansi_control

def render_object(target_object: SelmanComponent):
    ansi_control.set_cursor_location(target_object.object_position)
    sys.stdout.write(target_object.content)
