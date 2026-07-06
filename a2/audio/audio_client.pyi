from __future__ import annotations
import json as json
import unitree_sdk2py.rpc.client
from unitree_sdk2py.rpc.client import Client
__all__: list[str] = ['AUDIO_API_VERSION', 'AUDIO_ERR_COMM', 'AUDIO_SERVICE_NAME', 'AudioClient', 'Client', 'ROBOT_API_ID_AUDIO_ASR', 'ROBOT_API_ID_AUDIO_GET_VOLUME', 'ROBOT_API_ID_AUDIO_SET_RGB_LED', 'ROBOT_API_ID_AUDIO_SET_VOLUME', 'ROBOT_API_ID_AUDIO_START_PLAY', 'ROBOT_API_ID_AUDIO_STOP_PLAY', 'ROBOT_API_ID_AUDIO_TTS', 'json']


class AudioClient(unitree_sdk2py.rpc.client.Client):
    def GetVolume(self):
        ...
    def Init(self):
        ...
    def LedControl(self, R: int, G: int, B: int) -> int:
        ...
    def PlayStop(self, app_name: str) -> int:
        ...
    def PlayStream(self, app_name: str, stream_id: str, pcm_data: bytes):
        ...
    def SetVolume(self, volume: int) -> int:
        ...
    def TtsMaker(self, text: str, speaker_id: int) -> int:
        ...
    def __init__(self):
        ...
AUDIO_API_VERSION: str = '1.0.0.0'
AUDIO_ERR_COMM: int = 100
AUDIO_SERVICE_NAME: str = 'voice'
ROBOT_API_ID_AUDIO_ASR: int = 1002
ROBOT_API_ID_AUDIO_GET_VOLUME: int = 1005
ROBOT_API_ID_AUDIO_SET_RGB_LED: int = 1010
ROBOT_API_ID_AUDIO_SET_VOLUME: int = 1006
ROBOT_API_ID_AUDIO_START_PLAY: int = 1003
ROBOT_API_ID_AUDIO_STOP_PLAY: int = 1004
ROBOT_API_ID_AUDIO_TTS: int = 1001
