from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, uint8, uint16
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class BmsState_(IdlStruct):
    version_high: int
    version_low: int
    status: int
    soc: int
    current: int
    cycle: int
    bq_ntc: list[int]
    mcu_ntc: list[int]
    cell_vol: list[int]

    sample_info: SampleInfo

    def __init__(
        self,
        version_high: Annotated[int, "uint8"],
        version_low: Annotated[int, "uint8"],
        status: Annotated[int, "uint8"],
        soc: Annotated[int, "uint8"],
        current: Annotated[int, "int32"],
        cycle: Annotated[int, "uint16"],
        bq_ntc: Annotated[Sequence[Annotated[int, "uint8"]], array[uint8, 2]],
        mcu_ntc: Annotated[Sequence[Annotated[int, "uint8"]], array[uint8, 2]],
        cell_vol: Annotated[Sequence[Annotated[int, "uint16"]], array[uint16, 15]],
    ) -> None:
        ...
