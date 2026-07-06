from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, int16, uint32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class MotorState_(IdlStruct):
    mode: int
    q: float
    dq: float
    ddq: float
    tau_est: float
    temperature: list[int]
    vol: float
    sensor: list[int]
    motorstate: int
    reserve: list[int]

    sample_info: SampleInfo

    def __init__(
        self,
        mode: Annotated[int, "uint8"],
        q: Annotated[float, "float32"],
        dq: Annotated[float, "float32"],
        ddq: Annotated[float, "float32"],
        tau_est: Annotated[float, "float32"],
        temperature: Annotated[Sequence[Annotated[int, "int16"]], array[int16, 2]],
        vol: Annotated[float, "float32"],
        sensor: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 2]],
        motorstate: Annotated[int, "uint32"],
        reserve: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 4]],
    ) -> None:
        ...
