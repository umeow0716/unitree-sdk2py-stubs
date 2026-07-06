from __future__ import annotations
import math as math
import os as os
import pygame as pygame
import struct as struct
import time as time
__all__: list[str] = ['Axis', 'Button', 'Joystick', 'LogicJoystick', 'PyGameJoystick', 'math', 'os', 'pygame', 'struct', 'time']


class Axis:
    def __call__(self, data) -> None:
        ...
    def __init__(self) -> None:
        ...


class Button:
    def __call__(self, data) -> None:
        ...
    def __init__(self) -> None:
        ...
    def reset_click_count(self):
        """
        手动重置连续点击计数器
        """


class Joystick:
    def __init__(self) -> None:
        ...
    def combine(self):
        """

            Merge data from Joystick to wireless_remote

        """
    def extract(self, wireless_remote):
        """

            Extract data from unitree_joystick
            wireless_remote: uint8_t[40]

        """
    def reset_all_click_counts(self):
        """
        重置所有按键的连续点击计数器
        """
    def update(self):
        """

            Update the current handle key based on the original data
            Used to update flag bits such as on_pressed

            Examples:
            >>> new_A_data = 1
            >>> self.A( new_A_data )

        """


class LogicJoystick(PyGameJoystick):
    """
     Logic F710
    """
    def __init__(self) -> None:
        ...
    def update(self):
        ...


class PyGameJoystick(Joystick):
    def __init__(self) -> None:
        ...
    def print(self):
        ...
