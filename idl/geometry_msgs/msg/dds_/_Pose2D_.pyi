from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from typing import Annotated


class Pose2D_(IdlStruct):
    x: float
    y: float
    theta: float

    sample_info: SampleInfo

    def __init__(
        self,
        x: Annotated[float, "float64"],
        y: Annotated[float, "float64"],
        theta: Annotated[float, "float64"],
    ) -> None:
        ...
