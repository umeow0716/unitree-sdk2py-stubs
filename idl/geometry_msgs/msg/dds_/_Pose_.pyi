from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from unitree_sdk2py.idl.geometry_msgs.msg.dds_ import Point_
from unitree_sdk2py.idl.geometry_msgs.msg.dds_ import Quaternion_


class Pose_(IdlStruct):
    position: Point_
    orientation: Quaternion_

    sample_info: SampleInfo

    def __init__(self, position: Point_, orientation: Quaternion_) -> None:
        ...
