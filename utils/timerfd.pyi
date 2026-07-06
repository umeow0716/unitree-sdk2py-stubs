from __future__ import annotations
import _ctypes
import ctypes as ctypes
import math as math
import typing
from unitree_sdk2py.utils.clib_lookup import CLIBLookup
__all__: list[str] = ['CLIBLookup', 'ctypes', 'itimerspec', 'math', 'timerfd_create', 'timerfd_gettime', 'timerfd_settime', 'timespec']


class itimerspec(_ctypes.Structure):
    __slots__: typing.ClassVar[list] = ['interval', 'value']
    _fields_: typing.ClassVar[list] = [('interval', timespec), ('value', timespec)]
    @classmethod
    def from_seconds(cls, interval, value):
        ...


class timespec(_ctypes.Structure):
    __slots__: typing.ClassVar[list] = ['sec', 'nsec']
    _fields_: typing.ClassVar[list] = [('sec', ctypes.c_long), ('nsec', ctypes.c_long)]
    seconds = ...
    @classmethod
    def from_seconds(cls, secs):
        ...
timerfd_create: typing.Any
timerfd_gettime: typing.Any
timerfd_settime: typing.Any
