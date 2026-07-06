from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from unitree_sdk2py.idl.std_msgs.msg.dds_ import Header_
from unitree_sdk2py.idl.geometry_msgs.msg.dds_ import PoseWithCovariance_
from unitree_sdk2py.idl.geometry_msgs.msg.dds_ import TwistWithCovariance_


class Odometry_(IdlStruct):
    header: Header_
    child_frame_id: str
    pose: PoseWithCovariance_
    twist: TwistWithCovariance_

    sample_info: SampleInfo

    def __init__(
        self,
        header: Header_,
        child_frame_id: str,
        pose: PoseWithCovariance_,
        twist: TwistWithCovariance_,
    ) -> None:
        ...
