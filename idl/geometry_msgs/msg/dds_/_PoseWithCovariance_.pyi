from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence

from unitree_sdk2py.idl.geometry_msgs.msg.dds_ import Pose_


class PoseWithCovariance_(IdlStruct):
    pose: Pose_
    covariance: list[float]

    sample_info: SampleInfo

    def __init__(
        self,
        pose: Pose_,
        covariance: Annotated[Sequence[Annotated[float, "float64"]], array[Annotated[float, "float64"], 36]],
    ) -> None:
        ...
