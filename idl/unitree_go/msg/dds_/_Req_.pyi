from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo


class Req_(IdlStruct):
    uuid: str
    body: str

    sample_info: SampleInfo

    def __init__(self, uuid: str, body: str) -> None:
        ...
