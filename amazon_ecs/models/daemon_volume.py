from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .host_volume_properties import HostVolumeProperties, HostVolumePropertiesDict
from .log_driver_volume_configuration import LogDriverVolumeConfiguration, LogDriverVolumeConfigurationDict


class DaemonVolume(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the volume. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are
    allowed."""

    host: Optional[HostVolumeProperties] = UNSET
    log_driver_volume_configuration: Optional[LogDriverVolumeConfiguration] = Field(
        default=UNSET, alias="logDriverVolumeConfiguration"
    )


class DaemonVolumeDict(TypedDict):
    name: NotRequired[str]
    host: NotRequired[HostVolumePropertiesDict]
    log_driver_volume_configuration: NotRequired[LogDriverVolumeConfigurationDict]
