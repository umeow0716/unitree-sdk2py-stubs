from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from typing import Annotated


class TimeSpec_(IdlStruct):
    sec: int
    nanosec: int

    sample_info: SampleInfo

    def __init__(self, sec: Annotated[int, "int32"], nanosec: Annotated[int, "uint32"]) -> None:
        ...
