from __future__ import annotations
from enum import Enum
from threading import Condition
from threading import Thread
import time as time
from unitree_sdk2py.core.channel import ChannelFactory
from unitree_sdk2py.core.channel_name import ChannelType
from unitree_sdk2py.core.channel_name import GetClientChannelName
import unitree_sdk2py.idl.unitree_api.msg.dds_._Request_
from unitree_sdk2py.idl.unitree_api.msg.dds_._Request_ import Request_ as Request
import unitree_sdk2py.idl.unitree_api.msg.dds_._Response_
from unitree_sdk2py.idl.unitree_api.msg.dds_._Response_ import Response_ as Response
from unitree_sdk2py.rpc.request_future import RequestFuture
from unitree_sdk2py.rpc.request_future import RequestFutureQueue
__all__: list[str] = ['ChannelFactory', 'ChannelType', 'ClientStub', 'Condition', 'Enum', 'GetClientChannelName', 'Request', 'RequestFuture', 'RequestFutureQueue', 'Response', 'Thread', 'time']


class ClientStub:
    def Init(self):
        ...
    def RemoveFuture(self, requestId: int):
        ...
    def Send(self, request: unitree_sdk2py.idl.unitree_api.msg.dds_._Request_.Request_, timeout: float):
        ...
    def SendRequest(self, request: unitree_sdk2py.idl.unitree_api.msg.dds_._Request_.Request_, timeout: float):
        ...
    def _ClientStub__ResponseHandler(self, response: unitree_sdk2py.idl.unitree_api.msg.dds_._Response_.Response_):
        ...
    def __init__(self, serviceName: str):
        ...
