from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.driver import DriverOrStr


class LogDriverVolumeConfiguration(SdkBaseModel):
    driver: DriverOrStr
    """The log driver whose log files the volume contains. The only supported value is json-file."""


class LogDriverVolumeConfigurationDict(TypedDict):
    driver: DriverOrStr
