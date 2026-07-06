from __future__ import annotations
__all__: list[str] = ['Singleton']


class Singleton:
    _Singleton__instance = None
    @classmethod
    def __new__(cls, *args, **kwargs):
        ...
    def __init__(self):
        ...
