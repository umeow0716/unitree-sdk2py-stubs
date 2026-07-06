from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import sequence, uint8
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence

from unitree_sdk2py.idl.unitree_api.msg.dds_ import ResponseHeader_


class Response_(IdlStruct):
    header: ResponseHeader_
    data: str
    binary: list[int]

    sample_info: SampleInfo

    def __init__(
        self,
        header: ResponseHeader_,
        data: str,
        binary: Annotated[Sequence[Annotated[int, "uint8"]], sequence[uint8]],
    ) -> None:
        ...
