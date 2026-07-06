from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from unitree_sdk2py.idl.unitree_api.msg.dds_ import RequestIdentity_
from unitree_sdk2py.idl.unitree_api.msg.dds_ import ResponseStatus_


class ResponseHeader_(IdlStruct):
    identity: RequestIdentity_
    status: ResponseStatus_

    sample_info: SampleInfo

    def __init__(self, identity: RequestIdentity_, status: ResponseStatus_) -> None:
        ...
