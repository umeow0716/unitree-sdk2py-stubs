from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from typing import Annotated


class UwbSwitch_(IdlStruct):
    enabled: int

    sample_info: SampleInfo

    def __init__(self, enabled: Annotated[int, "uint8"]) -> None:
        ...
