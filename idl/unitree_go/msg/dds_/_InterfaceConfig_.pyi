from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, uint8
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class InterfaceConfig_(IdlStruct):
    mode: int
    value: int
    reserve: list[int]

    sample_info: SampleInfo

    def __init__(
        self,
        mode: Annotated[int, "uint8"],
        value: Annotated[int, "uint8"],
        reserve: Annotated[Sequence[Annotated[int, "uint8"]], array[uint8, 2]],
    ) -> None:
        ...
