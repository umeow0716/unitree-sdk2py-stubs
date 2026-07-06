from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from typing import Annotated


class RequestLease_(IdlStruct):
    id: int

    sample_info: SampleInfo

    def __init__(self, id: Annotated[int, "int64"]) -> None:
        ...
