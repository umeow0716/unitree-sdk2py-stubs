from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import sequence, uint8
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class Res_(IdlStruct):
    uuid: str
    data: list[int]
    body: str

    sample_info: SampleInfo

    def __init__(
        self,
        uuid: str,
        data: Annotated[Sequence[Annotated[int, "uint8"]], sequence[uint8]],
        body: str,
    ) -> None:
        ...
