from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import sequence, uint8
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class AudioData_(IdlStruct):
    time_frame: int
    data: list[int]

    sample_info: SampleInfo

    def __init__(
        self,
        time_frame: Annotated[int, "uint64"],
        data: Annotated[Sequence[Annotated[int, "uint8"]], sequence[uint8]],
    ) -> None:
        ...
