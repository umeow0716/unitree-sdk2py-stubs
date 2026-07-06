from __future__ import annotations
import json as json
import unitree_sdk2py.rpc.client
from unitree_sdk2py.rpc.client import Client
__all__: list[str] = ['Client', 'VIDEO_API_ID_GETIMAGESAMPLE', 'VIDEO_API_VERSION', 'VIDEO_SERVICE_NAME', 'VideoClient', 'json']


class VideoClient(unitree_sdk2py.rpc.client.Client):
    def GetImageSample(self):
        ...
    def Init(self):
        ...
    def __init__(self):
        ...
VIDEO_API_ID_GETIMAGESAMPLE: int = 1001
VIDEO_API_VERSION: str = '1.0.0.1'
VIDEO_SERVICE_NAME: str = 'videohub'
