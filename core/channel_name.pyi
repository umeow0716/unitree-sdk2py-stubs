from __future__ import annotations
import enum
from enum import Enum
import typing
__all__: list[str] = ['ChannelType', 'Enum', 'GetClientChannelName', 'GetServerChannelName']


class ChannelType(enum.Enum):
    RECV: typing.ClassVar[ChannelType]  # value = <ChannelType.RECV: 1>
    SEND: typing.ClassVar[ChannelType]  # value = <ChannelType.SEND: 0>
def GetClientChannelName(serviceName: str, channelType: ChannelType):
    ...
def GetServerChannelName(serviceName: str, channelType: ChannelType):
    ...
