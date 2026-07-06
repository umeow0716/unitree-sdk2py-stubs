from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, uint8
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class BmsCmd_(IdlStruct):
    cmd: int
    reserve: list[int]

    sample_info: SampleInfo

    def __init__(
        self,
        cmd: Annotated[int, "uint8"],
        reserve: Annotated[Sequence[Annotated[int, "uint8"]], array[uint8, 40]],
    ) -> None:
        ...
