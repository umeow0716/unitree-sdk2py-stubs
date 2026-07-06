from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, int16, uint8, uint16, uint32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence

from unitree_sdk2py.idl.unitree_go.msg.dds_ import IMUState_
from unitree_sdk2py.idl.unitree_go.msg.dds_ import MotorState_
from unitree_sdk2py.idl.unitree_go.msg.dds_ import BmsState_


class LowState_(IdlStruct):
    head: list[int]
    level_flag: int
    frame_reserve: int
    sn: list[int]
    version: list[int]
    bandwidth: int
    imu_state: IMUState_
    motor_state: list[MotorState_]
    bms_state: BmsState_
    foot_force: list[int]
    foot_force_est: list[int]
    tick: int
    wireless_remote: list[int]
    bit_flag: int
    adc_reel: float
    temperature_ntc1: int
    temperature_ntc2: int
    power_v: float
    power_a: float
    fan_frequency: list[int]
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
        imu_state: IMUState_,
        motor_state: Annotated[Sequence[MotorState_], array[MotorState_, 20]],
        bms_state: BmsState_,
        foot_force: Annotated[Sequence[Annotated[int, "int16"]], array[int16, 4]],
        foot_force_est: Annotated[Sequence[Annotated[int, "int16"]], array[int16, 4]],
        tick: Annotated[int, "uint32"],
        wireless_remote: Annotated[Sequence[Annotated[int, "uint8"]], array[uint8, 40]],
        bit_flag: Annotated[int, "uint8"],
        adc_reel: Annotated[float, "float32"],
        temperature_ntc1: Annotated[int, "uint8"],
        temperature_ntc2: Annotated[int, "uint8"],
        power_v: Annotated[float, "float32"],
        power_a: Annotated[float, "float32"],
        fan_frequency: Annotated[Sequence[Annotated[int, "uint16"]], array[uint16, 4]],
        reserve: Annotated[int, "uint32"],
        crc: Annotated[int, "uint32"],
    ) -> None:
        ...
