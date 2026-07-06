from __future__ import annotations
import unitree_sdk2py.rpc.client_base
from unitree_sdk2py.rpc.client_base import ClientBase
from unitree_sdk2py.rpc.lease_client import LeaseClient
__all__: list[str] = ['Client', 'ClientBase', 'LeaseClient', 'RPC_API_ID_INTERNAL_API_VERSION', 'RPC_API_ID_LEASE_APPLY', 'RPC_API_ID_LEASE_RENEWAL', 'RPC_ERR_CLIENT_API_DATA', 'RPC_ERR_CLIENT_API_NOT_MATCH', 'RPC_ERR_CLIENT_API_NOT_REG', 'RPC_ERR_CLIENT_API_TIMEOUT', 'RPC_ERR_CLIENT_LEASE_INVALID', 'RPC_ERR_CLIENT_SEND', 'RPC_ERR_SERVER_API_NOT_IMPL', 'RPC_ERR_SERVER_API_PARAMETER', 'RPC_ERR_SERVER_INTERNAL', 'RPC_ERR_SERVER_LEASE_DENIED', 'RPC_ERR_SERVER_LEASE_EXIST', 'RPC_ERR_SERVER_LEASE_NOT_EXIST', 'RPC_ERR_SERVER_SEND', 'RPC_ERR_UNKNOWN', 'RPC_INTERNAL_API_ID_MAX', 'RPC_LEASE_TERM', 'RPC_OK']


class Client(unitree_sdk2py.rpc.client_base.ClientBase):
    def GetApiVersion(self):
        ...
    def GetLeaseId(self):
        ...
    def GetServerApiVersion(self):
        ...
    def WaitLeaseApplied(self):
        ...
    def _Call(self, apiId: int, parameter: str):
        ...
    def _CallBinary(self, apiId: int, parameter: list):
        ...
    def _CallBinaryNoReply(self, apiId: int, parameter: list):
        ...
    def _CallNoReply(self, apiId: int, parameter: str):
        ...
    def _CallRequestWithParamAndBin(self, apiId: int, requestParamter: str, requestBinary: list):
        ...
    def _CallRequestWithParamAndBinNoReply(self, apiId: int, requestParamter: str, requestBinary: list):
        ...
    def _Client__CheckApi(self, apiId: int):
        ...
    def _RegistApi(self, apiId: int, proirity: int):
        ...
    def _SetApiVerson(self, apiVersion: str):
        ...
    def __init__(self, serviceName: str, enabaleLease: bool = False):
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
