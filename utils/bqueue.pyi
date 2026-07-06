from __future__ import annotations
from collections import deque
from threading import Condition
import typing
from typing import Any
__all__: list[str] = ['Any', 'BQueue', 'Condition', 'deque']


class BQueue:
    def Clear(self):
        ...
    def Get(self, timeout: float = None):
        ...
    def Interrupt(self, notifyAll: bool = False):
        ...
    def Put(self, x: typing.Any, replace: bool = False):
        ...
    def Size(self):
        ...
    def __init__(self, maxLen: int = 10):
        ...
