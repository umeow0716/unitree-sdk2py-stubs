from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import sequence
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence

from unitree_sdk2py.idl.unitree_go.msg.dds_ import MotorState_


class MotorStates_(IdlStruct):
    states: list[MotorState_]

    sample_info: SampleInfo

    def __init__(self, states: Annotated[Sequence[MotorState_], sequence[MotorState_]]) -> None:
        ...
