from __future__ import annotations
from cyclonedds.core import DDSException
from cyclonedds.core import Listener
import cyclonedds.domain
from cyclonedds.domain import Domain
from cyclonedds.domain import DomainParticipant
from cyclonedds.internal import InvalidSample
from cyclonedds.internal import dds_c_t
from cyclonedds.pub import DataWriter
import cyclonedds.qos
from cyclonedds.qos import Qos
from cyclonedds.sub import DataReader
from cyclonedds.topic import Topic
from cyclonedds.util import duration
import threading as threading
from threading import Event
from threading import Thread
import time as time
import typing
from typing import Any
from unitree_sdk2py.utils.bqueue import BQueue
import unitree_sdk2py.utils.singleton
from unitree_sdk2py.utils.singleton import Singleton
__all__: list[str] = ['Any', 'BQueue', 'Channel', 'ChannelConfigAutoDetermine', 'ChannelConfigHasInterface', 'ChannelFactory', 'ChannelFactoryInitialize', 'ChannelPublisher', 'ChannelSubscriber', 'DDSException', 'DataReader', 'DataWriter', 'Domain', 'DomainParticipant', 'Event', 'InvalidSample', 'Listener', 'Qos', 'Singleton', 'Thread', 'Topic', 'dds_c_t', 'duration', 'threading', 'time']


class Channel:
    """

        " internal class __Reader

    """
    _Channel__Reader = Channel.__Reader
    _Channel__Writer = Channel.__Writer
    def CloseReader(self):
        ...
    def CloseWriter(self):
        ...
    def Read(self, timeout: float = None):
        ...
    def SetReader(self, qos: cyclonedds.qos.Qos = None, handler: typing.Callable = None, queueLen: int = 0):
        ...
    def SetWriter(self, qos: cyclonedds.qos.Qos = None):
        ...
    def Write(self, sample: typing.Any, timeout: float = None):
        ...
    def __init__(self, participant: cyclonedds.domain.DomainParticipant, name: str, type: typing.Any, qos: cyclonedds.qos.Qos = None):
        ...


class ChannelFactory(unitree_sdk2py.utils.singleton.Singleton):
    _ChannelFactory__domain = None
    _ChannelFactory__init_lock: typing.ClassVar[typing.Any]  # value = <unlocked _thread.lock object at 0x7fef799e5140>
    _ChannelFactory__initialized: typing.ClassVar[bool] = False
    _ChannelFactory__participant = None
    _ChannelFactory__qos = None
    def CreateChannel(self, name: str, type: typing.Any):
        ...
    def CreateRecvChannel(self, name: str, type: typing.Any, handler: typing.Callable = None, queueLen: int = 0):
        ...
    def CreateSendChannel(self, name: str, type: typing.Any):
        ...
    def Init(self, id: int, networkInterface: str = None, qos: cyclonedds.qos.Qos = None):
        ...
    def __init__(self):
        ...


class ChannelPublisher:
    def Close(self):
        ...
    def Init(self):
        ...
    def Write(self, sample: typing.Any, timeout: float = None):
        ...
    def __init__(self, name: str, type: typing.Any):
        ...


class ChannelSubscriber:
    def Close(self):
        ...
    def Init(self, handler: typing.Callable = None, queueLen: int = 0):
        ...
    def Read(self, timeout: int = None):
        ...
    def __init__(self, name: str, type: typing.Any):
        ...
def ChannelFactoryInitialize(id: int = 0, networkInterface: str = None):
    ...
ChannelConfigAutoDetermine: str = '<?xml version="1.0" encoding="UTF-8" ?>\n    <CycloneDDS>\n        <Domain Id="any">\n            <General>\n                <Interfaces>\n                    <NetworkInterface autodetermine="true" priority="default" multicast="default" />\n                </Interfaces>\n            </General>\n        </Domain>\n    </CycloneDDS>'
ChannelConfigHasInterface: str = '<?xml version="1.0" encoding="UTF-8" ?>\n    <CycloneDDS>\n        <Domain Id="any">\n            <General>\n                <Interfaces>\n                    <NetworkInterface name="$__IF_NAME__$" priority="default" multicast="default"/>\n                </Interfaces>\n            </General>\n            <Tracing>\n                <Verbosity>config</Verbosity>\n            <OutputFile>/tmp/cdds.LOG</OutputFile>\n        </Tracing>\n        </Domain>\n    </CycloneDDS>'
