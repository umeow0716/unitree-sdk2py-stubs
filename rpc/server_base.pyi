from __future__ import annotations
import time as time
from typing import Any
from unitree_sdk2py.idl.unitree_api.msg.dds_._Request_ import Request_ as Request
import unitree_sdk2py.idl.unitree_api.msg.dds_._Response_
from unitree_sdk2py.idl.unitree_api.msg.dds_._Response_ import Response_ as Response
from unitree_sdk2py.rpc.server_stub import ServerStub
__all__: list[str] = ['Any', 'Request', 'Response', 'ServerBase', 'ServerStub', 'time']


class ServerBase:
    def GetName(self):
        ...
    def _SendResponse(self, response: unitree_sdk2py.idl.unitree_api.msg.dds_._Response_.Response_):
        ...
    def _SetServerRequestHandler(self, serverRequestHandler: typing.Callable):
        ...
    def _Start(self, enablePrioQueue: bool = False):
        ...
    def __init__(self, name: str):
        ...
