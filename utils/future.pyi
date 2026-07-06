from __future__ import annotations
import enum
from enum import Enum
from threading import Condition
import typing
from typing import Any
__all__: list[str] = ['Any', 'Condition', 'Enum', 'Future', 'FutureResult', 'FutureState']


class Future:
    def Fail(self, reason: str):
        ...
    def GetResult(self, timeout: float = None):
        ...
    def Ready(self, value):
        ...
    def Wait(self, timeout: float = None):
        ...
    def _Future__Fail(self, message: str):
        ...
    def _Future__IsDeferred(self):
        ...
    def _Future__IsFailed(self):
        ...
    def _Future__IsReady(self):
        ...
    def _Future__Ready(self, value):
        ...
    def _Future__Wait(self, timeout: float = None):
        ...
    def _Future__WaitResult(self, timeout: float = None):
        ...
    def __init__(self):
        ...


class FutureResult:
    FUTURE_ERR_FAILED: typing.ClassVar[int] = 2
    FUTURE_ERR_UNKNOWN: typing.ClassVar[int] = 3
    FUTURE_SUCC: typing.ClassVar[int] = 0
    FUTUTE_ERR_TIMEOUT: typing.ClassVar[int] = 1
    def __init__(self, code: int, msg: str, value: typing.Any = None):
        ...
    def __str__(self):
        ...


class FutureState(enum.Enum):
    DEFER: typing.ClassVar[FutureState]  # value = <FutureState.DEFER: 0>
    FAILED: typing.ClassVar[FutureState]  # value = <FutureState.FAILED: 2>
    READY: typing.ClassVar[FutureState]  # value = <FutureState.READY: 1>
