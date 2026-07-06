from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, uint8, uint32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence

from unitree_sdk2py.idl.unitree_go.msg.dds_ import MotorCmd_
from unitree_sdk2py.idl.unitree_go.msg.dds_ import BmsCmd_


class LowCmd_(IdlStruct):
    head: list[int]
    level_flag: int
    frame_reserve: int
    sn: list[int]
    version: list[int]
    bandwidth: int
    motor_cmd: list[MotorCmd_]
    bms_cmd: BmsCmd_
    wireless_remote: list[int]
    led: list[int]
    fan: list[int]
    gpio: int
    reserve: int
    crc: int

    sample_info: SampleInfo

    def __init__(
        self,
        head: Annotated[Sequence[Annotated[int, "uint8"]], array[uint8, 2]],
        level_flag: Annotated[int, "uint8"],
        frame_reserve: Annotated[int, "uint8"],
        sn: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 2]],
        version: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 2]],
        bandwidth: Annotated[int, "uint16"],
        motor_cmd: Annotated[Sequence[MotorCmd_], array[MotorCmd_, 20]],
        bms_cmd: BmsCmd_,
        wireless_remote: Annotated[Sequence[Annotated[int, "uint8"]], array[uint8, 40]],
        led: Annotated[Sequence[Annotated[int, "uint8"]], array[uint8, 12]],
        fan: Annotated[Sequence[Annotated[int, "uint8"]], array[uint8, 2]],
        gpio: Annotated[int, "uint8"],
        reserve: Annotated[int, "uint32"],
        crc: Annotated[int, "uint32"],
    ) -> None:
        ...
