from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from unitree_sdk2py.idl.geometry_msgs.msg.dds_ import Vector3_


class Twist_(IdlStruct):
    linear: Vector3_
    angular: Vector3_

    sample_info: SampleInfo

    def __init__(self, linear: Vector3_, angular: Vector3_) -> None:
        ...
