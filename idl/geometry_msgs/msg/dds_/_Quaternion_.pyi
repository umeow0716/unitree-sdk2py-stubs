from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from typing import Annotated


class Quaternion_(IdlStruct):
    x: float
    y: float
    z: float
    w: float

    sample_info: SampleInfo

    def __init__(
        self,
        x: Annotated[float, "float64"],
        y: Annotated[float, "float64"],
        z: Annotated[float, "float64"],
        w: Annotated[float, "float64"],
    ) -> None:
        ...
