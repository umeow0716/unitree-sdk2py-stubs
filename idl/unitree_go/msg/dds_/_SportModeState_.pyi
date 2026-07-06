from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, int16, float32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence

from unitree_sdk2py.idl.unitree_go.msg.dds_ import TimeSpec_
from unitree_sdk2py.idl.unitree_go.msg.dds_ import IMUState_
from unitree_sdk2py.idl.unitree_go.msg.dds_ import PathPoint_


class SportModeState_(IdlStruct):
    stamp: TimeSpec_
    error_code: int
    imu_state: IMUState_
    mode: int
    progress: float
    gait_type: int
    foot_raise_height: float
    position: list[float]
    body_height: float
    velocity: list[float]
    yaw_speed: float
    range_obstacle: list[float]
    foot_force: list[int]
    foot_position_body: list[float]
    foot_speed_body: list[float]
    path_point: list[PathPoint_]

    sample_info: SampleInfo

    def __init__(
        self,
        stamp: TimeSpec_,
        error_code: Annotated[int, "uint32"],
        imu_state: IMUState_,
        mode: Annotated[int, "uint8"],
        progress: Annotated[float, "float32"],
        gait_type: Annotated[int, "uint8"],
        foot_raise_height: Annotated[float, "float32"],
        position: Annotated[Sequence[Annotated[float, "float32"]], array[float32, 3]],
        body_height: Annotated[float, "float32"],
        velocity: Annotated[Sequence[Annotated[float, "float32"]], array[float32, 3]],
        yaw_speed: Annotated[float, "float32"],
        range_obstacle: Annotated[Sequence[Annotated[float, "float32"]], array[float32, 4]],
        foot_force: Annotated[Sequence[Annotated[int, "int16"]], array[int16, 4]],
        foot_position_body: Annotated[Sequence[Annotated[float, "float32"]], array[float32, 12]],
        foot_speed_body: Annotated[Sequence[Annotated[float, "float32"]], array[float32, 12]],
        path_point: Annotated[Sequence[PathPoint_], array[PathPoint_, 10]],
    ) -> None:
        ...
