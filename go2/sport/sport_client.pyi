from __future__ import annotations
import json as json
import unitree_sdk2py.rpc.client
from unitree_sdk2py.rpc.client import Client
__all__: list[str] = ['Client', 'PathPoint', 'SPORT_API_ID_AUTORECOVERY_GET', 'SPORT_API_ID_AUTORECOVERY_SET', 'SPORT_API_ID_BACKFLIP', 'SPORT_API_ID_BALANCESTAND', 'SPORT_API_ID_CLASSICWALK', 'SPORT_API_ID_CONTENT', 'SPORT_API_ID_CROSSSTEP', 'SPORT_API_ID_DAMP', 'SPORT_API_ID_DANCE1', 'SPORT_API_ID_DANCE2', 'SPORT_API_ID_ECONOMICGAIT', 'SPORT_API_ID_EULER', 'SPORT_API_ID_FREEAVOID', 'SPORT_API_ID_FREEBOUND', 'SPORT_API_ID_FREEJUMP', 'SPORT_API_ID_FREEWALK', 'SPORT_API_ID_FRONTFLIP', 'SPORT_API_ID_FRONTJUMP', 'SPORT_API_ID_FRONTPOUNCE', 'SPORT_API_ID_HANDSTAND', 'SPORT_API_ID_HEART', 'SPORT_API_ID_HELLO', 'SPORT_API_ID_LEFTFLIP', 'SPORT_API_ID_MOVE', 'SPORT_API_ID_POSE', 'SPORT_API_ID_RECOVERYSTAND', 'SPORT_API_ID_RISESIT', 'SPORT_API_ID_SCRAPE', 'SPORT_API_ID_SIT', 'SPORT_API_ID_SPEEDLEVEL', 'SPORT_API_ID_STANDDOWN', 'SPORT_API_ID_STANDUP', 'SPORT_API_ID_STATICWALK', 'SPORT_API_ID_STOPMOVE', 'SPORT_API_ID_STRETCH', 'SPORT_API_ID_SWITCHAVOIDMODE', 'SPORT_API_ID_SWITCHJOYSTICK', 'SPORT_API_ID_TROTRUN', 'SPORT_API_ID_WALKUPRIGHT', 'SPORT_API_VERSION', 'SPORT_ERR_CLIENT_POINT_PATH', 'SPORT_ERR_SERVER_NOT_INIT', 'SPORT_ERR_SERVER_OVERTIME', 'SPORT_PATH_POINT_SIZE', 'SPORT_SERVICE_NAME', 'SportClient', 'json']


class PathPoint:
    def __init__(self, timeFromStart: float, x: float, y: float, yaw: float, vx: float, vy: float, vyaw: float):
        ...


class SportClient(unitree_sdk2py.rpc.client.Client):
    def AutoRecoveryGet(self):
        ...
    def AutoRecoverySet(self, enabled: bool):
        ...
    def BackFlip(self):
        ...
    def BalanceStand(self):
        ...
    def ClassicWalk(self, flag: bool):
        ...
    def Content(self):
        ...
    def CrossStep(self, flag: bool):
        ...
    def Damp(self):
        ...
    def Dance1(self):
        ...
    def Dance2(self):
        ...
    def Euler(self, roll: float, pitch: float, yaw: float):
        ...
    def FreeAvoid(self, flag: bool):
        ...
    def FreeBound(self, flag: bool):
        ...
    def FreeJump(self, flag: bool):
        ...
    def FreeWalk(self):
        ...
    def FrontFlip(self):
        ...
    def FrontJump(self):
        ...
    def FrontPounce(self):
        ...
    def HandStand(self, flag: bool):
        ...
    def Heart(self):
        ...
    def Hello(self):
        ...
    def Init(self):
        ...
    def LeftFlip(self):
        ...
    def Move(self, vx: float, vy: float, vyaw: float):
        ...
    def Pose(self, flag: bool):
        ...
    def RecoveryStand(self):
        ...
    def RiseSit(self):
        ...
    def Scrape(self):
        ...
    def Sit(self):
        ...
    def SpeedLevel(self, level: int):
        ...
    def StandDown(self):
        ...
    def StandUp(self):
        ...
    def StaticWalk(self):
        ...
    def StopMove(self):
        ...
    def Stretch(self):
        ...
    def SwitchAvoidMode(self):
        ...
    def SwitchJoystick(self, on: bool):
        ...
    def TrotRun(self):
        ...
    def WalkUpright(self, flag: bool):
        ...
    def __init__(self, enableLease: bool = False):
        ...
SPORT_API_ID_AUTORECOVERY_GET: int = 2055
SPORT_API_ID_AUTORECOVERY_SET: int = 2054
SPORT_API_ID_BACKFLIP: int = 2043
SPORT_API_ID_BALANCESTAND: int = 1002
SPORT_API_ID_CLASSICWALK: int = 2049
SPORT_API_ID_CONTENT: int = 1020
SPORT_API_ID_CROSSSTEP: int = 2051
SPORT_API_ID_DAMP: int = 1001
SPORT_API_ID_DANCE1: int = 1022
SPORT_API_ID_DANCE2: int = 1023
SPORT_API_ID_ECONOMICGAIT: int = 1063
SPORT_API_ID_EULER: int = 1007
SPORT_API_ID_FREEAVOID: int = 2048
SPORT_API_ID_FREEBOUND: int = 2046
SPORT_API_ID_FREEJUMP: int = 2047
SPORT_API_ID_FREEWALK: int = 2045
SPORT_API_ID_FRONTFLIP: int = 1030
SPORT_API_ID_FRONTJUMP: int = 1031
SPORT_API_ID_FRONTPOUNCE: int = 1032
SPORT_API_ID_HANDSTAND: int = 2044
SPORT_API_ID_HEART: int = 1036
SPORT_API_ID_HELLO: int = 1016
SPORT_API_ID_LEFTFLIP: int = 2041
SPORT_API_ID_MOVE: int = 1008
SPORT_API_ID_POSE: int = 1028
SPORT_API_ID_RECOVERYSTAND: int = 1006
SPORT_API_ID_RISESIT: int = 1010
SPORT_API_ID_SCRAPE: int = 1029
SPORT_API_ID_SIT: int = 1009
SPORT_API_ID_SPEEDLEVEL: int = 1015
SPORT_API_ID_STANDDOWN: int = 1005
SPORT_API_ID_STANDUP: int = 1004
SPORT_API_ID_STATICWALK: int = 1061
SPORT_API_ID_STOPMOVE: int = 1003
SPORT_API_ID_STRETCH: int = 1017
SPORT_API_ID_SWITCHAVOIDMODE: int = 2058
SPORT_API_ID_SWITCHJOYSTICK: int = 1027
SPORT_API_ID_TROTRUN: int = 1062
SPORT_API_ID_WALKUPRIGHT: int = 2050
SPORT_API_VERSION: str = '1.0.0.1'
SPORT_ERR_CLIENT_POINT_PATH: int = 4101
SPORT_ERR_SERVER_NOT_INIT: int = 4202
SPORT_ERR_SERVER_OVERTIME: int = 4201
SPORT_PATH_POINT_SIZE: int = 30
SPORT_SERVICE_NAME: str = 'sport'
