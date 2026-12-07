from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_managed_ebs_volume_configuration import (
    ServiceManagedEbsVolumeConfiguration,
    ServiceManagedEbsVolumeConfigurationDict,
)


class ServiceVolumeConfiguration(SdkBaseModel):
    name: str
    """The name of the volume. This value must match the volume name from the Volume object in the task definition."""

    managed_ebs_volume: Optional[ServiceManagedEbsVolumeConfiguration] = Field(default=UNSET, alias="managedEBSVolume")


class ServiceVolumeConfigurationDict(TypedDict):
    name: str
    managed_ebs_volume: NotRequired[ServiceManagedEbsVolumeConfigurationDict]
