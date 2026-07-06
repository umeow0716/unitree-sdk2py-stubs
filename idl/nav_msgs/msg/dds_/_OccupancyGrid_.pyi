from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import sequence, uint8
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence

from unitree_sdk2py.idl.std_msgs.msg.dds_ import Header_
from unitree_sdk2py.idl.nav_msgs.msg.dds_ import MapMetaData_


class OccupancyGrid_(IdlStruct):
    header: Header_
    info: MapMetaData_
    data: list[int]

    sample_info: SampleInfo

    def __init__(
        self,
        header: Header_,
        info: MapMetaData_,
        data: Annotated[Sequence[Annotated[int, "uint8"]], sequence[uint8]],
    ) -> None:
        ...
