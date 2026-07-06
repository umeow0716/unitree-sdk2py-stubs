from __future__ import annotations
import json as json
import unitree_sdk2py.rpc.client
from unitree_sdk2py.rpc.client import Client
__all__: list[str] = ['Client', 'LOCO_API_VERSION', 'LOCO_SERVICE_NAME', 'LocoClient', 'ROBOT_API_ID_LOCO_GET_BALANCE_MODE', 'ROBOT_API_ID_LOCO_GET_FSM_ID', 'ROBOT_API_ID_LOCO_GET_FSM_MODE', 'ROBOT_API_ID_LOCO_GET_PHASE', 'ROBOT_API_ID_LOCO_GET_STAND_HEIGHT', 'ROBOT_API_ID_LOCO_GET_SWING_HEIGHT', 'ROBOT_API_ID_LOCO_SET_BALANCE_MODE', 'ROBOT_API_ID_LOCO_SET_FSM_ID', 'ROBOT_API_ID_LOCO_SET_STAND_HEIGHT', 'ROBOT_API_ID_LOCO_SET_SWING_HEIGHT', 'ROBOT_API_ID_LOCO_SET_VELOCITY', 'json']


class LocoClient(unitree_sdk2py.rpc.client.Client):
    def Damp(self):
        ...
    def HighStand(self):
        ...
    def Init(self):
        ...
    def LowStand(self):
        ...
    def Move(self, vx: float, vy: float, vyaw: float, continous_move: bool = False):
        ...
    def SetFsmId(self, fsm_id: int):
        ...
    def SetStandHeight(self, stand_height: float):
        ...
    def SetVelocity(self, vx: float, vy: float, omega: float, duration: float = 1.0):
        ...
    def StandUp(self):
        ...
    def Start(self):
        ...
    def StopMove(self):
        ...
    def ZeroTorque(self):
        ...
    def __init__(self):
        ...
LOCO_API_VERSION: str = '2.0.0.0'
LOCO_SERVICE_NAME: str = 'loco'
ROBOT_API_ID_LOCO_GET_BALANCE_MODE: int = 8003
ROBOT_API_ID_LOCO_GET_FSM_ID: int = 8001
ROBOT_API_ID_LOCO_GET_FSM_MODE: int = 8002
ROBOT_API_ID_LOCO_GET_PHASE: int = 8006
ROBOT_API_ID_LOCO_GET_STAND_HEIGHT: int = 8005
ROBOT_API_ID_LOCO_GET_SWING_HEIGHT: int = 8004
ROBOT_API_ID_LOCO_SET_BALANCE_MODE: int = 8102
ROBOT_API_ID_LOCO_SET_FSM_ID: int = 8101
ROBOT_API_ID_LOCO_SET_STAND_HEIGHT: int = 8104
ROBOT_API_ID_LOCO_SET_SWING_HEIGHT: int = 8103
ROBOT_API_ID_LOCO_SET_VELOCITY: int = 8105
