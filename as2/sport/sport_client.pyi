from __future__ import annotations
import json as json
import unitree_sdk2py.rpc.client
from unitree_sdk2py.rpc.client import Client
__all__: list[str] = ['Client', 'ROBOT_SPORT_API_ID_BACKFLIP', 'ROBOT_SPORT_API_ID_BALANCESTAND', 'ROBOT_SPORT_API_ID_BIPEDSTAND', 'ROBOT_SPORT_API_ID_BODYHEIGHT', 'ROBOT_SPORT_API_ID_BODYPOSITION', 'ROBOT_SPORT_API_ID_DAMP', 'ROBOT_SPORT_API_ID_EULER', 'ROBOT_SPORT_API_ID_FRONTFLIP', 'ROBOT_SPORT_API_ID_GETSTATE', 'ROBOT_SPORT_API_ID_HANDSTAND', 'ROBOT_SPORT_API_ID_LEFTSIDEGAIT', 'ROBOT_SPORT_API_ID_MOVE', 'ROBOT_SPORT_API_ID_RECOVERYSTAND', 'ROBOT_SPORT_API_ID_RIGHTSIDEGAIT', 'ROBOT_SPORT_API_ID_SETAUTORECOVERY', 'ROBOT_SPORT_API_ID_SPEEDLEVEL', 'ROBOT_SPORT_API_ID_STANDDOWN', 'ROBOT_SPORT_API_ID_STANDUP', 'ROBOT_SPORT_API_ID_STOPMOVE', 'ROBOT_SPORT_API_ID_SWITCHGAIT', 'ROBOT_SPORT_API_ID_SWITCHJOYSTICK', 'ROBOT_SPORT_API_VERSION', 'ROBOT_SPORT_SERVICE_NAME', 'SPORT_ERR_SERVER_NOT_INIT', 'SPORT_ERR_SERVER_OVERTIME', 'SportClient', 'json']


class SportClient(unitree_sdk2py.rpc.client.Client):
    def BackFlip(self) -> int:
        ...
    def BalanceStand(self) -> int:
        ...
    def BipedStand(self, enter: int) -> int:
        ...
    def BodyHeight(self, height: float) -> int:
        ...
    def BodyPosition(self, x: float, y: float, z: float, yaw: float) -> int:
        ...
    def Damp(self) -> int:
        ...
    def Euler(self, roll: float, pitch: float, yaw: float) -> int:
        ...
    def FrontFlip(self) -> int:
        ...
    def GetState(self, state_map: typing.Dict[str, str]) -> int:
        ...
    def HandStand(self, enter: int) -> int:
        ...
    def Init(self):
        ...
    def LeftSideGait(self, enter: int) -> int:
        ...
    def Move(self, vx: float, vy: float, vyaw: float) -> int:
        ...
    def RecoveryStand(self) -> int:
        ...
    def RightSideGait(self, enter: int) -> int:
        ...
    def SetAutoRecovery(self, switch_on: int) -> int:
        ...
    def SpeedLevel(self, level: int) -> int:
        ...
    def StandDown(self) -> int:
        ...
    def StandUp(self) -> int:
        ...
    def StopMove(self) -> int:
        ...
    def SwitchGait(self, gait_type: int) -> int:
        ...
    def SwitchJoystick(self, switch_on: int) -> int:
        ...
    def __init__(self):
        ...
ROBOT_SPORT_API_ID_BACKFLIP: int = 1021
ROBOT_SPORT_API_ID_BALANCESTAND: int = 1002
ROBOT_SPORT_API_ID_BIPEDSTAND: int = 1019
ROBOT_SPORT_API_ID_BODYHEIGHT: int = 1013
ROBOT_SPORT_API_ID_BODYPOSITION: int = 1009
ROBOT_SPORT_API_ID_DAMP: int = 1001
ROBOT_SPORT_API_ID_EULER: int = 1007
ROBOT_SPORT_API_ID_FRONTFLIP: int = 1020
ROBOT_SPORT_API_ID_GETSTATE: int = 1034
ROBOT_SPORT_API_ID_HANDSTAND: int = 1018
ROBOT_SPORT_API_ID_LEFTSIDEGAIT: int = 1016
ROBOT_SPORT_API_ID_MOVE: int = 1008
ROBOT_SPORT_API_ID_RECOVERYSTAND: int = 1006
ROBOT_SPORT_API_ID_RIGHTSIDEGAIT: int = 1017
ROBOT_SPORT_API_ID_SETAUTORECOVERY: int = 1040
ROBOT_SPORT_API_ID_SPEEDLEVEL: int = 1015
ROBOT_SPORT_API_ID_STANDDOWN: int = 1005
ROBOT_SPORT_API_ID_STANDUP: int = 1004
ROBOT_SPORT_API_ID_STOPMOVE: int = 1003
ROBOT_SPORT_API_ID_SWITCHGAIT: int = 1011
ROBOT_SPORT_API_ID_SWITCHJOYSTICK: int = 1041
ROBOT_SPORT_API_VERSION: str = '1.0.0.1'
ROBOT_SPORT_SERVICE_NAME: str = 'sport'
SPORT_ERR_SERVER_NOT_INIT: int = 4205
SPORT_ERR_SERVER_OVERTIME: int = 4201
