from __future__ import annotations
import ctypes as ctypes
import os as os
__all__: list[str] = ['CLIBCheckError', 'CLIBLookup', 'clib', 'ctypes', 'os']
def CLIBCheckError(ret, func, args):
    ...
def CLIBLookup(name, resType, argTypes):
    ...
clib: ctypes.CDLL  # value = <CDLL 'None', handle 7fef7da925f0 at 0x7fef7bceb530>
