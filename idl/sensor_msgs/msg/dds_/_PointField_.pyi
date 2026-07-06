from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from typing import Annotated


class PointField_(IdlStruct):
    name: str
    offset: int
    datatype: int
    count: int

    sample_info: SampleInfo

    def __init__(
        self,
        name: str,
        offset: Annotated[int, "uint32"],
        datatype: Annotated[int, "uint8"],
        count: Annotated[int, "uint32"],
    ) -> None:
        ...
