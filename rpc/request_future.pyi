from __future__ import annotations
from _thread import allocate_lock as Lock
from enum import Enum
from threading import Condition
from unitree_sdk2py.idl.unitree_api.msg.dds_._Response_ import Response_ as Response
import unitree_sdk2py.utils.future
from unitree_sdk2py.utils.future import Future
from unitree_sdk2py.utils.future import FutureResult
__all__: list[str] = ['Condition', 'Enum', 'Future', 'FutureResult', 'Lock', 'RequestFuture', 'RequestFutureQueue', 'Response']


class RequestFuture(unitree_sdk2py.utils.future.Future):
    def GetRequestId(self):
        ...
    def SetRequestId(self, requestId: int):
        ...
    def __init__(self):
        ...


class RequestFutureQueue:
    def Get(self, requestId: int):
        ...
    def Remove(self, requestId: int):
        ...
    def Set(self, requestId: int, future: RequestFuture):
        ...
    def __init__(self):
        ...
