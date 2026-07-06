from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, int16, uint16, uint32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class BmsState_(IdlStruct):
    version_high: int
    version_low: int
    fn: int
    cell_vol: list[int]
    bmsvoltage: list[int]
    current: int
    soc: int
    soh: int
    temperature: list[int]
    cycle: int
    manufacturer_date: int
    bmsstate: list[int]
    reserve: list[int]

    sample_info: SampleInfo

    def __init__(
        self,
        version_high: Annotated[int, "uint8"],
        version_low: Annotated[int, "uint8"],
        fn: Annotated[int, "uint8"],
        cell_vol: Annotated[Sequence[Annotated[int, "uint16"]], array[uint16, 40]],
        bmsvoltage: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 3]],
        current: Annotated[int, "int32"],
        soc: Annotated[int, "uint8"],
        soh: Annotated[int, "uint8"],
        temperature: Annotated[Sequence[Annotated[int, "int16"]], array[int16, 12]],
        cycle: Annotated[int, "uint16"],
        manufacturer_date: Annotated[int, "uint16"],
        bmsstate: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 5]],
        reserve: Annotated[Sequence[Annotated[int, "uint32"]], array[uint32, 3]],
    ) -> None:
        ...
