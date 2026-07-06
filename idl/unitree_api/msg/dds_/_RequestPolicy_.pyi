from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from typing import Annotated


class RequestPolicy_(IdlStruct):
    priority: int
    noreply: bool

    sample_info: SampleInfo

    def __init__(self, priority: Annotated[int, "int32"], noreply: bool) -> None:
        ...
