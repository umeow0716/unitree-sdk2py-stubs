from __future__ import annotations
from _thread import allocate_lock as Lock
import time as time
from unitree_sdk2py.utils.thread import RecurrentThread
__all__: list[str] = ['HZSample', 'Lock', 'RecurrentThread', 'time']


class HZSample:
    def Sample(self):
        ...
    def Start(self):
        ...
    def TimerFunc(self):
        ...
    def __init__(self, interval: float = 1.0):
        ...
