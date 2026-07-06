from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from typing import Annotated


class Point32_(IdlStruct):
    x: float
    y: float
    z: float

    sample_info: SampleInfo

    def __init__(
        self,
        x: Annotated[float, "float32"],
        y: Annotated[float, "float32"],
        z: Annotated[float, "float32"],
    ) -> None:
        ...
