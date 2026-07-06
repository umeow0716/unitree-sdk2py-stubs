from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, sequence, float32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class HeightMap_(IdlStruct):
    stamp: float
    frame_id: str
    resolution: float
    width: int
    height: int
    origin: list[float]
    data: list[float]

    sample_info: SampleInfo

    def __init__(
        self,
        stamp: Annotated[float, "float64"],
        frame_id: str,
        resolution: Annotated[float, "float32"],
        width: Annotated[int, "uint32"],
        height: Annotated[int, "uint32"],
        origin: Annotated[Sequence[Annotated[float, "float32"]], array[float32, 2]],
        data: Annotated[Sequence[Annotated[float, "float32"]], sequence[float32]],
    ) -> None:
        ...
