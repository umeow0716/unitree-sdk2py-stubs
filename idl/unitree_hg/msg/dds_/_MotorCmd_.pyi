from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from typing import Annotated


class MotorCmd_(IdlStruct):
    mode: int
    q: float
    dq: float
    tau: float
    kp: float
    kd: float
    reserve: int

    sample_info: SampleInfo

    def __init__(
        self,
        mode: Annotated[int, "uint8"],
        q: Annotated[float, "float32"],
        dq: Annotated[float, "float32"],
        tau: Annotated[float, "float32"],
        kp: Annotated[float, "float32"],
        kd: Annotated[float, "float32"],
        reserve: Annotated[int, "uint32"],
    ) -> None:
        ...
