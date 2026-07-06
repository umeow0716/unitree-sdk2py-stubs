from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from typing import Annotated

from unitree_sdk2py.idl.builtin_interfaces.msg.dds_ import Time_
from unitree_sdk2py.idl.geometry_msgs.msg.dds_ import Pose_


class MapMetaData_(IdlStruct):
    map_load_time: Time_
    resolution: float
    width: int
    height: int
    origin: Pose_

    sample_info: SampleInfo

    def __init__(
        self,
        map_load_time: Time_,
        resolution: Annotated[float, "float32"],
        width: Annotated[int, "uint32"],
        height: Annotated[int, "uint32"],
        origin: Pose_,
    ) -> None:
        ...
