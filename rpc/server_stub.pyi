from __future__ import annotations
from enum import Enum
from threading import Condition
from threading import Thread
import time as time
from typing import Any
from unitree_sdk2py.core.channel import ChannelFactory
from unitree_sdk2py.core.channel_name import ChannelType
from unitree_sdk2py.core.channel_name import GetServerChannelName
import unitree_sdk2py.idl.unitree_api.msg.dds_._Request_
from unitree_sdk2py.idl.unitree_api.msg.dds_._Request_ import Request_ as Request
import unitree_sdk2py.idl.unitree_api.msg.dds_._Response_
from unitree_sdk2py.idl.unitree_api.msg.dds_._Response_ import Response_ as Response
from unitree_sdk2py.utils.bqueue import BQueue
__all__: list[str] = ['Any', 'BQueue', 'ChannelFactory', 'ChannelType', 'Condition', 'Enum', 'GetServerChannelName', 'Request', 'Response', 'ServerStub', 'Thread', 'time']


class ServerStub:
    def Init(self, serverRequestHander: typing.Callable, enablePriority: bool = False):
        ...
    def Send(self, response: unitree_sdk2py.idl.unitree_api.msg.dds_._Response_.Response_, timeout: float):
        ...
    def _ServerStub__Enqueue(self, request: unitree_sdk2py.idl.unitree_api.msg.dds_._Request_.Request_):
        ...
    def _ServerStub__PrioQueueThreadFunc(self):
        ...
    def _ServerStub__QueueThreadFunc(self):
        ...
    def __init__(self, serviceName: str):
        ...
