from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, uint8, uint32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence

from unitree_sdk2py.idl.unitree_hg.msg.dds_ import IMUState_
from unitree_sdk2py.idl.unitree_hg.msg.dds_ import MotorState_


class LowState_(IdlStruct):
    version: list[int]
    mode_pr: int
    mode_machine: int
    tick: int
    imu_state: IMUState_
    motor_state: list[MotorState_]
    wireless_remote: list[int]
    reserve: list[int]
    crc: int

    sample_info: SampleInfo

    def __init__(
        self,
        version: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 2]],
        mode_pr: Annotated[int, "uint8"],
        mode_machine: Annotated[int, "uint8"],
        tick: Annotated[int, "uint32"],
        imu_state: IMUState_,
        motor_state: Annotated[Sequence[MotorState_], array[MotorState_, 35]],
        wireless_remote: Annotated[Sequence[Annotated[int, "uint8"]], array[uint8, 40]],
        reserve: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 4]],
        crc: Annotated[int, "uint32"],
    ) -> None:
        ...
