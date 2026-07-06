from __future__ import annotations
import ctypes as ctypes
import errno as errno
import math as math
import os as os
import struct as struct
import sys as sys
import threading as threading
from unitree_sdk2py.utils.clib_lookup import CLIBLookup
import unitree_sdk2py.utils.future
from unitree_sdk2py.utils.future import Future
from unitree_sdk2py.utils.timerfd import itimerspec
from unitree_sdk2py.utils.timerfd import timespec
__all__: list[str] = ['CLIBLookup', 'Future', 'RecurrentThread', 'Thread', 'ctypes', 'errno', 'itimerspec', 'math', 'os', 'struct', 'sys', 'threading', 'timerfd_create', 'timerfd_gettime', 'timerfd_settime', 'timespec']


class RecurrentThread(Thread):
    def Wait(self, timeout: float = None):
        ...
    def _RecurrentThread__LoopFunc(self):
        ...
    def _RecurrentThread__LoopFunc_0(self):
        ...
    def __init__(self, interval: float = 1.0, target = None, name = None, args = tuple(), kwargs = None):
        ...


class Thread(unitree_sdk2py.utils.future.Future):
    def GetId(self):
        ...
    def GetNativeId(self):
        ...
    def Start(self):
        ...
    def _Thread__ThreadFunc(self):
        ...
    def __init__(self, target = None, name = None, args = tuple(), kwargs = None):
        ...
timerfd_create: typing.Any
timerfd_gettime: typing.Any
timerfd_settime: typing.Any
