from __future__ import annotations
import json as json
import unitree_sdk2py.rpc.client
from unitree_sdk2py.rpc.client import Client
__all__: list[str] = ['BackVideoClient', 'Client', 'ROBOT_BACK_VIDEO_API_ID_GETIMAGESAMPLE', 'ROBOT_BACK_VIDEO_API_VERSION', 'ROBOT_BACK_VIDEO_SERVICE_NAME', 'json']


class BackVideoClient(unitree_sdk2py.rpc.client.Client):
    def GetImageSample(self):
        ...
    def Init(self):
        ...
    def __init__(self):
        ...
ROBOT_BACK_VIDEO_API_ID_GETIMAGESAMPLE: int = 1001
ROBOT_BACK_VIDEO_API_VERSION: str = '1.0.0.0'
ROBOT_BACK_VIDEO_SERVICE_NAME: str = 'back_videohub'
