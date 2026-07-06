from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.internal import SampleInfo

from unitree_sdk2py.idl.unitree_api.msg.dds_ import RequestIdentity_
from unitree_sdk2py.idl.unitree_api.msg.dds_ import RequestLease_
from unitree_sdk2py.idl.unitree_api.msg.dds_ import RequestPolicy_


class RequestHeader_(IdlStruct):
    identity: RequestIdentity_
    lease: RequestLease_
    policy: RequestPolicy_

    sample_info: SampleInfo

    def __init__(self, identity: RequestIdentity_, lease: RequestLease_, policy: RequestPolicy_) -> None:
        ...
