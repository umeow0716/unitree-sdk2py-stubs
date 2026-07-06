from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, uint8, float32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class UwbState_(IdlStruct):
    version: list[int]
    channel: int
    joy_mode: int
    orientation_est: float
    pitch_est: float
    distance_est: float
    yaw_est: float
    tag_roll: float
    tag_pitch: float
    tag_yaw: float
    base_roll: float
    base_pitch: float
    base_yaw: float
    joystick: list[float]
    error_state: int
    buttons: int
    enabled_from_app: int

    sample_info: SampleInfo

    def __init__(
        self,
        version: Annotated[Sequence[Annotated[int, "uint8"]], array[uint8, 2]],
        channel: Annotated[int, "uint8"],
        joy_mode: Annotated[int, "uint8"],
        orientation_est: Annotated[float, "float32"],
        pitch_est: Annotated[float, "float32"],
        distance_est: Annotated[float, "float32"],
        yaw_est: Annotated[float, "float32"],
        tag_roll: Annotated[float, "float32"],
        tag_pitch: Annotated[float, "float32"],
        tag_yaw: Annotated[float, "float32"],
        base_roll: Annotated[float, "float32"],
        base_pitch: Annotated[float, "float32"],
        base_yaw: Annotated[float, "float32"],
        joystick: Annotated[Sequence[Annotated[float, "float32"]], array[float32, 2]],
        error_state: Annotated[int, "uint8"],
        buttons: Annotated[int, "uint8"],
        enabled_from_app: Annotated[int, "uint8"],
    ) -> None:
        ...
