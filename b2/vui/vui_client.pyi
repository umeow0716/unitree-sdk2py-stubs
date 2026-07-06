from __future__ import annotations
import json as json
import unitree_sdk2py.rpc.client
from unitree_sdk2py.rpc.client import Client
__all__: list[str] = ['Client', 'VUI_API_ID_GETBRIGHTNESS', 'VUI_API_ID_GETSWITCH', 'VUI_API_ID_GETVOLUME', 'VUI_API_ID_SETBRIGHTNESS', 'VUI_API_ID_SETSWITCH', 'VUI_API_ID_SETVOLUME', 'VUI_API_VERSION', 'VUI_SERVICE_NAME', 'VuiClient', 'json']


class VuiClient(unitree_sdk2py.rpc.client.Client):
    def GetBrightness(self):
        ...
    def GetSwitch(self):
        ...
    def GetVolume(self):
        ...
    def Init(self):
        ...
    def SetBrightness(self, level: int):
        ...
    def SetSwitch(self, enable: int):
        ...
    def SetVolume(self, level: int):
        ...
    def __init__(self):
        ...
VUI_API_ID_GETBRIGHTNESS: int = 1006
VUI_API_ID_GETSWITCH: int = 1002
VUI_API_ID_GETVOLUME: int = 1004
VUI_API_ID_SETBRIGHTNESS: int = 1005
VUI_API_ID_SETSWITCH: int = 1001
VUI_API_ID_SETVOLUME: int = 1003
VUI_API_VERSION: str = '1.0.0.1'
VUI_SERVICE_NAME: str = 'vui'
