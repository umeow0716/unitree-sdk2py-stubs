from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from unitree_sdk2py.idl.std_msgs.msg.dds_ import Header_
from unitree_sdk2py.idl.geometry_msgs.msg.dds_ import PoseWithCovariance_


class PoseWithCovarianceStamped_(IdlStruct):
    header: Header_
    pose: PoseWithCovariance_

    sample_info: SampleInfo

    def __init__(self, header: Header_, pose: PoseWithCovariance_) -> None:
        ...
