from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, uint32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class MotorCmd_(IdlStruct):
    mode: int
    q: float
    dq: float
    tau: float
    kp: float
    kd: float
    reserve: list[int]

    sample_info: SampleInfo

    def __init__(
        self,
        mode: Annotated[int, "uint8"],
        q: Annotated[float, "float32"],
        dq: Annotated[float, "float32"],
        tau: Annotated[float, "float32"],
        kp: Annotated[float, "float32"],
        kd: Annotated[float, "float32"],
        reserve: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 3]],
    ) -> None:
        ...
