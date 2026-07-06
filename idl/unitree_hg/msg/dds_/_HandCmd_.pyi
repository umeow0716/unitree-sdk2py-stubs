from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, sequence, uint32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence

from unitree_sdk2py.idl.unitree_hg.msg.dds_ import MotorCmd_


class HandCmd_(IdlStruct):
    motor_cmd: list[MotorCmd_]
    reserve: list[int]

    sample_info: SampleInfo

    def __init__(
        self,
        motor_cmd: Annotated[Sequence[MotorCmd_], sequence[MotorCmd_]],
        reserve: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 4]],
    ) -> None:
        ...
