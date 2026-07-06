from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, float64
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence

from unitree_sdk2py.idl.geometry_msgs.msg.dds_ import Twist_


class TwistWithCovariance_(IdlStruct):
    twist: Twist_
    covariance: list[float]

    sample_info: SampleInfo

    def __init__(
        self,
        twist: Twist_,
        covariance: Annotated[Sequence[Annotated[float, "float64"]], array[float64, 36]],
    ) -> None:
        ...
