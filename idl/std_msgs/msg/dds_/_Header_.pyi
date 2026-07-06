from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from unitree_sdk2py.idl.builtin_interfaces.msg.dds_ import Time_


class Header_(IdlStruct):
    stamp: Time_
    frame_id: str

    sample_info: SampleInfo

    def __init__(self, stamp: Time_, frame_id: str) -> None:
        ...
