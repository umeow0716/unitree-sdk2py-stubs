from __future__ import annotations
import time as time
from unitree_sdk2py.idl.unitree_api.msg.dds_._RequestHeader_ import RequestHeader_ as RequestHeader
from unitree_sdk2py.idl.unitree_api.msg.dds_._RequestIdentity_ import RequestIdentity_ as RequestIdentity
from unitree_sdk2py.idl.unitree_api.msg.dds_._RequestLease_ import RequestLease_ as RequestLease
from unitree_sdk2py.idl.unitree_api.msg.dds_._RequestPolicy_ import RequestPolicy_ as RequestPolicy
from unitree_sdk2py.idl.unitree_api.msg.dds_._Request_ import Request_ as Request
from unitree_sdk2py.rpc.client_stub import ClientStub
from unitree_sdk2py.utils.future import FutureResult
__all__: list[str] = ['ClientBase', 'ClientStub', 'FutureResult', 'RPC_API_ID_INTERNAL_API_VERSION', 'RPC_API_ID_LEASE_APPLY', 'RPC_API_ID_LEASE_RENEWAL', 'RPC_ERR_CLIENT_API_DATA', 'RPC_ERR_CLIENT_API_NOT_MATCH', 'RPC_ERR_CLIENT_API_NOT_REG', 'RPC_ERR_CLIENT_API_TIMEOUT', 'RPC_ERR_CLIENT_LEASE_INVALID', 'RPC_ERR_CLIENT_SEND', 'RPC_ERR_SERVER_API_NOT_IMPL', 'RPC_ERR_SERVER_API_PARAMETER', 'RPC_ERR_SERVER_INTERNAL', 'RPC_ERR_SERVER_LEASE_DENIED', 'RPC_ERR_SERVER_LEASE_EXIST', 'RPC_ERR_SERVER_LEASE_NOT_EXIST', 'RPC_ERR_SERVER_SEND', 'RPC_ERR_UNKNOWN', 'RPC_INTERNAL_API_ID_MAX', 'RPC_LEASE_TERM', 'RPC_OK', 'Request', 'RequestHeader', 'RequestIdentity', 'RequestLease', 'RequestPolicy', 'time']


class ClientBase:
    def SetTimeout(self, timeout: float):
        ...
    def _CallBase(self, apiId: int, parameter: str, proirity: int = 0, leaseId: int = 0):
        ...
    def _CallBinaryBase(self, apiId: int, parameter: list, proirity: int, leaseId: int):
        ...
    def _CallBinaryNoReplyBase(self, apiId: int, parameter: list, proirity: int, leaseId: int):
        ...
    def _CallNoReplyBase(self, apiId: int, parameter: str, proirity: int, leaseId: int):
        ...
    def _CallRequestWithParamAndBinBase(self, apiId: int, requestParamter: str, requestBinary: list, proirity: int = 0, leaseId: int = 0):
        ...
    def _CallRequestWithParamAndBinNoReplyBase(self, apiId: int, requestParamter: str, requestBinary: list, proirity: int, leaseId: int):
        ...
    def _ClientBase__SetHeader(self, apiId: int, leaseId: int, priority: int, noReply: bool):
        ...
    def __init__(self, serviceName: str):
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
