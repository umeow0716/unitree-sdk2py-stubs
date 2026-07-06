from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import sequence
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence

from unitree_sdk2py.idl.unitree_go.msg.dds_ import MotorCmd_


class MotorCmds_(IdlStruct):
    cmds: list[MotorCmd_]

    sample_info: SampleInfo

    def __init__(self, cmds: Annotated[Sequence[MotorCmd_], sequence[MotorCmd_]]) -> None:
        ...
