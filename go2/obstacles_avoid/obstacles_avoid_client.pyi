from __future__ import annotations
import json as json
import unitree_sdk2py.rpc.client
from unitree_sdk2py.rpc.client import Client
__all__: list[str] = ['Client', 'OBSTACLES_AVOID_API_ID_MOVE', 'OBSTACLES_AVOID_API_ID_SWITCH_GET', 'OBSTACLES_AVOID_API_ID_SWITCH_SET', 'OBSTACLES_AVOID_API_ID_USE_REMOTE_COMMAND_FROM_API', 'OBSTACLES_AVOID_API_VERSION', 'OBSTACLES_AVOID_SERVICE_NAME', 'ObstaclesAvoidClient', 'json']


class ObstaclesAvoidClient(unitree_sdk2py.rpc.client.Client):
    def Init(self):
        ...
    def Move(self, vx: float, vy: float, vyaw: float):
        ...
    def MoveToAbsolutePosition(self, vx: float, vy: float, vyaw: float):
        ...
    def MoveToIncrementPosition(self, vx: float, vy: float, vyaw: float):
        ...
    def SwitchGet(self):
        ...
    def SwitchSet(self, on: bool):
        ...
    def UseRemoteCommandFromApi(self, isRemoteCommandsFromApi: bool):
        ...
    def __init__(self):
        ...
OBSTACLES_AVOID_API_ID_MOVE: int = 1003
OBSTACLES_AVOID_API_ID_SWITCH_GET: int = 1002
OBSTACLES_AVOID_API_ID_SWITCH_SET: int = 1001
OBSTACLES_AVOID_API_ID_USE_REMOTE_COMMAND_FROM_API: int = 1004
OBSTACLES_AVOID_API_VERSION: str = '1.0.0.2'
OBSTACLES_AVOID_SERVICE_NAME: str = 'obstacles_avoid'
