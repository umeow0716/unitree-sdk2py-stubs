from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, uint32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class MotorState_(IdlStruct):
    mode: int
    q: float
    dq: float
    ddq: float
    tau_est: float
    q_raw: float
    dq_raw: float
    ddq_raw: float
    temperature: int
    lost: int
    reserve: list[int]

    sample_info: SampleInfo

    def __init__(
        self,
        mode: Annotated[int, "uint8"],
        q: Annotated[float, "float32"],
        dq: Annotated[float, "float32"],
        ddq: Annotated[float, "float32"],
        tau_est: Annotated[float, "float32"],
        q_raw: Annotated[float, "float32"],
        dq_raw: Annotated[float, "float32"],
        ddq_raw: Annotated[float, "float32"],
        temperature: Annotated[int, "uint8"],
        lost: Annotated[int, "uint32"],
        reserve: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 2]],
    ) -> None:
        ...
