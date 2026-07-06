from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, int16, uint16, uint32, float32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class MainBoardState_(IdlStruct):
    fan_state: list[int]
    temperature: list[int]
    value: list[float]
    state: list[int]

    sample_info: SampleInfo

    def __init__(
        self,
        fan_state: Annotated[Sequence[Annotated[int, "uint16"]], array[uint16, 6]],
        temperature: Annotated[Sequence[Annotated[int, "int16"]], array[int16, 6]],
        value: Annotated[Sequence[Annotated[float, "float32"]], array[float32, 6]],
        state: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 6]],
    ) -> None:
        ...
