from __future__ import annotations
import time as time
from typing import Any
import unitree_sdk2py.idl.unitree_api.msg.dds_._Request_
from unitree_sdk2py.idl.unitree_api.msg.dds_._Request_ import Request_ as Request
from unitree_sdk2py.idl.unitree_api.msg.dds_._ResponseHeader_ import ResponseHeader_ as ResponseHeader
from unitree_sdk2py.idl.unitree_api.msg.dds_._ResponseStatus_ import ResponseStatus_ as ResponseStatus
from unitree_sdk2py.idl.unitree_api.msg.dds_._Response_ import Response_ as Response
from unitree_sdk2py.rpc.lease_server import LeaseServer
import unitree_sdk2py.rpc.server_base
from unitree_sdk2py.rpc.server_base import ServerBase
__all__: list[str] = ['Any', 'LeaseServer', 'RPC_API_ID_INTERNAL_API_VERSION', 'RPC_API_ID_LEASE_APPLY', 'RPC_API_ID_LEASE_RENEWAL', 'RPC_ERR_CLIENT_API_DATA', 'RPC_ERR_CLIENT_API_NOT_MATCH', 'RPC_ERR_CLIENT_API_NOT_REG', 'RPC_ERR_CLIENT_API_TIMEOUT', 'RPC_ERR_CLIENT_LEASE_INVALID', 'RPC_ERR_CLIENT_SEND', 'RPC_ERR_SERVER_API_NOT_IMPL', 'RPC_ERR_SERVER_API_PARAMETER', 'RPC_ERR_SERVER_INTERNAL', 'RPC_ERR_SERVER_LEASE_DENIED', 'RPC_ERR_SERVER_LEASE_EXIST', 'RPC_ERR_SERVER_LEASE_NOT_EXIST', 'RPC_ERR_SERVER_SEND', 'RPC_ERR_UNKNOWN', 'RPC_INTERNAL_API_ID_MAX', 'RPC_LEASE_TERM', 'RPC_OK', 'Request', 'Response', 'ResponseHeader', 'ResponseStatus', 'Server', 'ServerBase', 'time']


class Server(unitree_sdk2py.rpc.server_base.ServerBase):
    def GetApiVersion(self):
        ...
    def Init(self):
        ...
    def Start(self, enablePrioQueue: bool = False):
        ...
    def StartLease(self, term: float = 1.0):
        ...
    def _RegistBinaryHandler(self, apiId: int, handler: typing.Callable, checkLease: bool):
        ...
    def _RegistHandler(self, apiId: int, handler: typing.Callable, checkLease: bool):
        ...
    def _Server__CheckLeaseDenied(self, leaseId: int):
        ...
    def _Server__GetBinaryHandler(self, apiId: int):
        ...
    def _Server__GetHandler(self, apiId: int):
        ...
    def _Server__IsBinary(self, apiId):
        ...
    def _Server__ServerRequestHandler(self, request: unitree_sdk2py.idl.unitree_api.msg.dds_._Request_.Request_):
        ...
    def _SetApiVersion(self, apiVersion: str):
        ...
    def __init__(self, name: str):
        ...
RPC_API_ID_INTERNAL_API_VERSION: int = 1
RPC_API_ID_LEASE_APPLY: int = 101
RPC_API_ID_LEASE_RENEWAL: int = 102
RPC_ERR_CLIENT_API_DATA: int = 3106
RPC_ERR_CLIENT_API_NOT_MATCH: int = 3105
RPC_ERR_CLIENT_API_NOT_REG: int = 3103
RPC_ERR_CLIENT_API_TIMEOUT: int = 3104
RPC_ERR_CLIENT_LEASE_INVALID: int = 3107
RPC_ERR_CLIENT_SEND: int = 3102
RPC_ERR_SERVER_API_NOT_IMPL: int = 3203
RPC_ERR_SERVER_API_PARAMETER: int = 3204
RPC_ERR_SERVER_INTERNAL: int = 3202
RPC_ERR_SERVER_LEASE_DENIED: int = 3205
RPC_ERR_SERVER_LEASE_EXIST: int = 3207
RPC_ERR_SERVER_LEASE_NOT_EXIST: int = 3206
RPC_ERR_SERVER_SEND: int = 3201
RPC_ERR_UNKNOWN: int = 3001
RPC_INTERNAL_API_ID_MAX: int = 100
RPC_LEASE_TERM: float = 1.0
RPC_OK: int = 0
