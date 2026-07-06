from __future__ import annotations
import json as json
import unitree_sdk2py.rpc.client
from unitree_sdk2py.rpc.client import Client
__all__: list[str] = ['Client', 'MOTION_SWITCHER_API_ID_CHECK_MODE', 'MOTION_SWITCHER_API_ID_GET_SILENT', 'MOTION_SWITCHER_API_ID_RELEASE_MODE', 'MOTION_SWITCHER_API_ID_SELECT_MODE', 'MOTION_SWITCHER_API_ID_SET_SILENT', 'MOTION_SWITCHER_API_VERSION', 'MOTION_SWITCHER_SERVICE_NAME', 'MotionSwitcherClient', 'json']


class MotionSwitcherClient(unitree_sdk2py.rpc.client.Client):
    def CheckMode(self):
        ...
    def Init(self):
        ...
    def ReleaseMode(self):
        ...
    def SelectMode(self, nameOrAlias):
        ...
    def __init__(self):
        ...
MOTION_SWITCHER_API_ID_CHECK_MODE: int = 1001
MOTION_SWITCHER_API_ID_GET_SILENT: int = 1005
MOTION_SWITCHER_API_ID_RELEASE_MODE: int = 1003
MOTION_SWITCHER_API_ID_SELECT_MODE: int = 1002
MOTION_SWITCHER_API_ID_SET_SILENT: int = 1004
MOTION_SWITCHER_API_VERSION: str = '1.0.0.1'
MOTION_SWITCHER_SERVICE_NAME: str = 'motion_switcher'
