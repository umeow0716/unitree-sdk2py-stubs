from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from typing import Annotated


class PathPoint_(IdlStruct):
    t_from_start: float
    x: float
    y: float
    yaw: float
    vx: float
    vy: float
    vyaw: float

    sample_info: SampleInfo

    def __init__(
        self,
        t_from_start: Annotated[float, "float32"],
        x: Annotated[float, "float32"],
        y: Annotated[float, "float32"],
        yaw: Annotated[float, "float32"],
        vx: Annotated[float, "float32"],
        vy: Annotated[float, "float32"],
        vyaw: Annotated[float, "float32"],
    ) -> None:
        ...
