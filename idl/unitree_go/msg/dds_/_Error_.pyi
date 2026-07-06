from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from typing import Annotated


class Error_(IdlStruct):
    source: int
    state: int

    sample_info: SampleInfo

    def __init__(self, source: Annotated[int, "uint32"], state: Annotated[int, "uint32"]) -> None:
        ...
