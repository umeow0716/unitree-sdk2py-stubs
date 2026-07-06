from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, float32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class IMUState_(IdlStruct):
    quaternion: list[float]
    gyroscope: list[float]
    accelerometer: list[float]
    rpy: list[float]
    temperature: int

    sample_info: SampleInfo

    def __init__(
        self,
        quaternion: Annotated[Sequence[Annotated[float, "float32"]], array[float32, 4]],
        gyroscope: Annotated[Sequence[Annotated[float, "float32"]], array[float32, 3]],
        accelerometer: Annotated[Sequence[Annotated[float, "float32"]], array[float32, 3]],
        rpy: Annotated[Sequence[Annotated[float, "float32"]], array[float32, 3]],
        temperature: Annotated[int, "int16"],
    ) -> None:
        ...
