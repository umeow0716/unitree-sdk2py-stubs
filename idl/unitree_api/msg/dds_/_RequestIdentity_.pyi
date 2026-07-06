from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from typing import Annotated


class RequestIdentity_(IdlStruct):
    id: int
    api_id: int

    sample_info: SampleInfo

    def __init__(self, id: Annotated[int, "int64"], api_id: Annotated[int, "int64"]) -> None:
        ...
