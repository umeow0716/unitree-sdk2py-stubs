from __future__ import annotations
import ctypes as ctypes
import cyclonedds as cyclonedds
from cyclonedds import idl
import os as os
import platform as platform
import struct as struct
import unitree_sdk2py.idl.unitree_go.msg.dds_._LowCmd_
from unitree_sdk2py.idl.unitree_go.msg.dds_._LowCmd_ import LowCmd_
import unitree_sdk2py.idl.unitree_go.msg.dds_._LowState_
from unitree_sdk2py.idl.unitree_go.msg.dds_._LowState_ import LowState_
import unitree_sdk2py.idl.unitree_hg.msg.dds_._LowCmd_
from unitree_sdk2py.idl.unitree_hg.msg.dds_._LowCmd_ import LowCmd_ as HGLowCmd_
import unitree_sdk2py.idl.unitree_hg.msg.dds_._LowState_
from unitree_sdk2py.idl.unitree_hg.msg.dds_._LowState_ import LowState_ as HGLowState_
import unitree_sdk2py.utils.singleton
from unitree_sdk2py.utils.singleton import Singleton
__all__: list[str] = ['CRC', 'HGLowCmd_', 'HGLowState_', 'LowCmd_', 'LowState_', 'Singleton', 'ctypes', 'cyclonedds', 'idl', 'os', 'platform', 'struct']


class CRC(unitree_sdk2py.utils.singleton.Singleton):
    def Crc(self, msg: cyclonedds.idl.IdlStruct):
        ...
    def _CRC__Crc32(self, data):
        ...
    def _CRC__PackHGLowCmd(self, cmd: unitree_sdk2py.idl.unitree_hg.msg.dds_._LowCmd_.LowCmd_):
        ...
    def _CRC__PackHGLowState(self, state: unitree_sdk2py.idl.unitree_hg.msg.dds_._LowState_.LowState_):
        ...
    def _CRC__PackLowCmd(self, cmd: unitree_sdk2py.idl.unitree_go.msg.dds_._LowCmd_.LowCmd_):
        ...
    def _CRC__PackLowState(self, state: unitree_sdk2py.idl.unitree_go.msg.dds_._LowState_.LowState_):
        ...
    def _CRC__Trans(self, packData):
        ...
    def __init__(self):
        ...
    def _crc_ctypes(self, data):
        ...
    def _crc_py(self, data):
        ...
