from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from typing import Annotated


class WirelessController_(IdlStruct):
    lx: float
    ly: float
    rx: float
    ry: float
    keys: int

    sample_info: SampleInfo

    def __init__(
        self,
        lx: Annotated[float, "float32"],
        ly: Annotated[float, "float32"],
        rx: Annotated[float, "float32"],
        ry: Annotated[float, "float32"],
        keys: Annotated[int, "uint16"],
    ) -> None:
        ...
