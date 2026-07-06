from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, sequence, uint32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence

from unitree_sdk2py.idl.unitree_hg.msg.dds_ import MotorState_
from unitree_sdk2py.idl.unitree_hg.msg.dds_ import PressSensorState_
from unitree_sdk2py.idl.unitree_hg.msg.dds_ import IMUState_


class HandState_(IdlStruct):
    motor_state: list[MotorState_]
    press_sensor_state: list[PressSensorState_]
    imu_state: IMUState_
    power_v: float
    power_a: float
    system_v: float
    device_v: float
    error: list[int]
    reserve: list[int]

    sample_info: SampleInfo

    def __init__(
        self,
        motor_state: Annotated[Sequence[MotorState_], sequence[MotorState_]],
        press_sensor_state: Annotated[Sequence[PressSensorState_], sequence[PressSensorState_]],
        imu_state: IMUState_,
        power_v: Annotated[float, "float32"],
        power_a: Annotated[float, "float32"],
        system_v: Annotated[float, "float32"],
        device_v: Annotated[float, "float32"],
        error: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 2]],
        reserve: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 2]],
    ) -> None:
        ...
