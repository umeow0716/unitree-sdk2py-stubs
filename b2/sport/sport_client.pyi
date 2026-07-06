from __future__ import annotations
import json as json
import unitree_sdk2py.rpc.client
from unitree_sdk2py.rpc.client import Client
__all__: list[str] = ['Client', 'PathPoint', 'ROBOT_SPORT_API_ID_AUTORECOVERY_SET', 'ROBOT_SPORT_API_ID_BALANCESTAND', 'ROBOT_SPORT_API_ID_BODYHEIGHT', 'ROBOT_SPORT_API_ID_CLASSICWALK', 'ROBOT_SPORT_API_ID_CONTINUOUSGAIT', 'ROBOT_SPORT_API_ID_DAMP', 'ROBOT_SPORT_API_ID_FASTWALK', 'ROBOT_SPORT_API_ID_FREEEULER', 'ROBOT_SPORT_API_ID_FREEWALK', 'ROBOT_SPORT_API_ID_HANDSTAND', 'ROBOT_SPORT_API_ID_MOVE', 'ROBOT_SPORT_API_ID_MOVETOPOS', 'ROBOT_SPORT_API_ID_RECOVERYSTAND', 'ROBOT_SPORT_API_ID_SPEEDLEVEL', 'ROBOT_SPORT_API_ID_STANDDOWN', 'ROBOT_SPORT_API_ID_STANDUP', 'ROBOT_SPORT_API_ID_STOPMOVE', 'ROBOT_SPORT_API_ID_SWITCHGAIT', 'ROBOT_SPORT_API_ID_SWITCHMOVEMODE', 'ROBOT_SPORT_API_ID_TRAJECTORYFOLLOW', 'ROBOT_SPORT_API_ID_VISIONWALK', 'SPORT_API_VERSION', 'SPORT_ERR_CLIENT_POINT_PATH', 'SPORT_ERR_SERVER_NOT_INIT', 'SPORT_ERR_SERVER_OVERTIME', 'SPORT_PATH_POINT_SIZE', 'SPORT_SERVICE_NAME', 'SportClient', 'json']


class PathPoint:
    def __init__(self, timeFromStart: float, x: float, y: float, yaw: float, vx: float, vy: float, vyaw: float):
        ...


class SportClient(unitree_sdk2py.rpc.client.Client):
    def AutoRecoverySet(self, flag: int):
        ...
    def BalanceStand(self):
        ...
    def BodyHeight(self, height: float):
        ...
    def ClassicWalk(self, flag: bool):
        ...
    def ContinuousGait(self, flag: int):
        ...
    def Damp(self):
        ...
    def FastWalk(self, flag: bool):
        ...
    def FreeEuler(self, flag: bool):
        ...
    def FreeWalk(self):
        ...
    def HandStand(self, flag: int):
        ...
    def Init(self):
        ...
    def Move(self, vx: float, vy: float, vyaw: float):
        ...
    def MoveToPos(self, x: float, y: float, yaw: float):
        ...
    def RecoveryStand(self):
        ...
    def SpeedLevel(self, level: int):
        ...
    def StandDown(self):
        ...
    def StandUp(self):
        ...
    def StopMove(self):
        ...
    def SwitchGait(self, t: int):
        ...
    def SwitchMoveMode(self, flag: bool):
        ...
    def TrajectoryFollow(self, path: list):
        ...
    def VisionWalk(self, flag: bool):
        ...
    def __init__(self, enableLease: bool = False):
        ...
ROBOT_SPORT_API_ID_AUTORECOVERY_SET: int = 1040
ROBOT_SPORT_API_ID_BALANCESTAND: int = 1002
ROBOT_SPORT_API_ID_BODYHEIGHT: int = 1013
ROBOT_SPORT_API_ID_CLASSICWALK: int = 1049
ROBOT_SPORT_API_ID_CONTINUOUSGAIT: int = 1019
ROBOT_SPORT_API_ID_DAMP: int = 1001
ROBOT_SPORT_API_ID_FASTWALK: int = 1050
ROBOT_SPORT_API_ID_FREEEULER: int = 1051
ROBOT_SPORT_API_ID_FREEWALK: int = 1045
ROBOT_SPORT_API_ID_HANDSTAND: int = 1039
ROBOT_SPORT_API_ID_MOVE: int = 1008
ROBOT_SPORT_API_ID_MOVETOPOS: int = 1036
ROBOT_SPORT_API_ID_RECOVERYSTAND: int = 1006
ROBOT_SPORT_API_ID_SPEEDLEVEL: int = 1015
ROBOT_SPORT_API_ID_STANDDOWN: int = 1005
ROBOT_SPORT_API_ID_STANDUP: int = 1004
ROBOT_SPORT_API_ID_STOPMOVE: int = 1003
ROBOT_SPORT_API_ID_SWITCHGAIT: int = 1011
ROBOT_SPORT_API_ID_SWITCHMOVEMODE: int = 1038
ROBOT_SPORT_API_ID_TRAJECTORYFOLLOW: int = 1018
ROBOT_SPORT_API_ID_VISIONWALK: int = 1101
SPORT_API_VERSION: str = '1.0.0.1'
SPORT_ERR_CLIENT_POINT_PATH: int = 4101
SPORT_ERR_SERVER_NOT_INIT: int = 4202
SPORT_ERR_SERVER_OVERTIME: int = 4201
SPORT_PATH_POINT_SIZE: int = 30
SPORT_SERVICE_NAME: str = 'sport'
