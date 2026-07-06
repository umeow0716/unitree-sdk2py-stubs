from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import sequence, uint8
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class Go2FrontVideoData_(IdlStruct):
    time_frame: int
    video720p: list[int]
    video360p: list[int]
    video180p: list[int]

    sample_info: SampleInfo

    def __init__(
        self,
        time_frame: Annotated[int, "uint64"],
        video720p: Annotated[Sequence[Annotated[int, "uint8"]], sequence[uint8]],
        video360p: Annotated[Sequence[Annotated[int, "uint8"]], sequence[uint8]],
        video180p: Annotated[Sequence[Annotated[int, "uint8"]], sequence[uint8]],
    ) -> None:
        ...
