from __future__ import annotations

from cyclonedds.idl import IdlStruct
from cyclonedds.idl.types import array, float32
from cyclonedds.internal import SampleInfo

from typing import Annotated, Sequence


class LidarState_(IdlStruct):
    stamp: float
    firmware_version: str
    software_version: str
    sdk_version: str
    sys_rotation_speed: float
    com_rotation_speed: float
    error_state: int
    cloud_frequency: float
    cloud_packet_loss_rate: float
    cloud_size: int
    cloud_scan_num: int
    imu_frequency: float
    imu_packet_loss_rate: float
    imu_rpy: list[float]
    serial_recv_stamp: float
    serial_buffer_size: int
    serial_buffer_read: int

    sample_info: SampleInfo

    def __init__(
        self,
        stamp: Annotated[float, "float64"],
        firmware_version: str,
        software_version: str,
        sdk_version: str,
        sys_rotation_speed: Annotated[float, "float32"],
        com_rotation_speed: Annotated[float, "float32"],
        error_state: Annotated[int, "uint8"],
        cloud_frequency: Annotated[float, "float32"],
        cloud_packet_loss_rate: Annotated[float, "float32"],
        cloud_size: Annotated[int, "uint32"],
        cloud_scan_num: Annotated[int, "uint32"],
        imu_frequency: Annotated[float, "float32"],
        imu_packet_loss_rate: Annotated[float, "float32"],
        imu_rpy: Annotated[Sequence[Annotated[float, "float32"]], array[float32, 3]],
        serial_recv_stamp: Annotated[float, "float64"],
        serial_buffer_size: Annotated[int, "uint32"],
        serial_buffer_read: Annotated[int, "uint32"],
    ) -> None:
        ...
