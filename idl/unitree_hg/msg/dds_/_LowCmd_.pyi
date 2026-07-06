from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, uint32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence

from unitree_sdk2py.idl.unitree_hg.msg.dds_ import MotorCmd_


class LowCmd_(IdlStruct):
    mode_pr: int
    mode_machine: int
    motor_cmd: list[MotorCmd_]
    reserve: list[int]
    crc: int

    sample_info: SampleInfo

    def __init__(
        self,
        mode_pr: Annotated[int, "uint8"],
        mode_machine: Annotated[int, "uint8"],
        motor_cmd: Annotated[Sequence[MotorCmd_], array[MotorCmd_, 35]],
        reserve: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 4]],
        crc: Annotated[int, "uint32"],
    ) -> None:
        ...
