from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, float32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class PressSensorState_(IdlStruct):
    pressure: list[float]
    temperature: list[float]
    lost: int
    reserve: int

    sample_info: SampleInfo

    def __init__(
        self,
        pressure: Annotated[Sequence[Annotated[float, "float32"]], array[float32, 12]],
        temperature: Annotated[Sequence[Annotated[float, "float32"]], array[float32, 12]],
        lost: Annotated[int, "uint32"],
        reserve: Annotated[int, "uint32"],
    ) -> None:
        ...
