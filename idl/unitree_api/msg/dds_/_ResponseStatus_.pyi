from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from typing import Annotated


class ResponseStatus_(IdlStruct):
    code: int

    sample_info: SampleInfo

    def __init__(self, code: Annotated[int, "int32"]) -> None:
        ...
