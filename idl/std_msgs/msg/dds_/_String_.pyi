from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo


class String_(IdlStruct):
    data: str

    sample_info: SampleInfo

    def __init__(self, data: str) -> None:
        ...
