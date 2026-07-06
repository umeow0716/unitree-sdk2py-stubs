from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import sequence, uint8
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence

from unitree_sdk2py.idl.std_msgs.msg.dds_ import Header_
from unitree_sdk2py.idl.sensor_msgs.msg.dds_ import PointField_


class PointCloud2_(IdlStruct):
    header: Header_
    height: int
    width: int
    fields: list[PointField_]
    is_bigendian: bool
    point_step: int
    row_step: int
    data: list[int]
    is_dense: bool

    sample_info: SampleInfo

    def __init__(
        self,
        header: Header_,
        height: Annotated[int, "uint32"],
        width: Annotated[int, "uint32"],
        fields: Annotated[Sequence[PointField_], sequence[PointField_]],
        is_bigendian: bool,
        point_step: Annotated[int, "uint32"],
        row_step: Annotated[int, "uint32"],
        data: Annotated[Sequence[Annotated[int, "uint8"]], sequence[uint8]],
        is_dense: bool,
    ) -> None:
        ...
