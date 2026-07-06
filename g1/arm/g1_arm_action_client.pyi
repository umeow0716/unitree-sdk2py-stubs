from __future__ import annotations
import json as json
import unitree_sdk2py.rpc.client
from unitree_sdk2py.rpc.client import Client
__all__: list[str] = ['ARM_ACTION_API_VERSION', 'ARM_ACTION_SERVICE_NAME', 'Client', 'G1ArmActionClient', 'ROBOT_API_ID_ARM_ACTION_EXECUTE_ACTION', 'ROBOT_API_ID_ARM_ACTION_GET_ACTION_LIST', 'action_map', 'json']


class G1ArmActionClient(unitree_sdk2py.rpc.client.Client):
    def ExecuteAction(self, action_id: int):
        ...
    def GetActionList(self):
        ...
    def Init(self):
        ...
    def __init__(self):
        ...
ARM_ACTION_API_VERSION: str = '1.0.0.14'
ARM_ACTION_SERVICE_NAME: str = 'arm'
ROBOT_API_ID_ARM_ACTION_EXECUTE_ACTION: int = 7106
ROBOT_API_ID_ARM_ACTION_GET_ACTION_LIST: int = 7107
action_map: dict = {'release arm': 99, 'two-hand kiss': 11, 'left kiss': 12, 'right kiss': 13, 'hands up': 15, 'clap': 17, 'high five': 18, 'hug': 19, 'heart': 20, 'right heart': 21, 'reject': 22, 'right hand up': 23, 'x-ray': 24, 'face wave': 25, 'high wave': 26, 'shake hand': 27}
