from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_managed_ebs_volume_configuration import (
    TaskManagedEbsVolumeConfiguration,
    TaskManagedEbsVolumeConfigurationDict,
)


class TaskVolumeConfiguration(SdkBaseModel):
    name: str
    """The name of the volume. This value must match the volume name from the Volume object in the task definition."""

    managed_ebs_volume: Optional[TaskManagedEbsVolumeConfiguration] = Field(default=UNSET, alias="managedEBSVolume")


class TaskVolumeConfigurationDict(TypedDict):
    name: str
    managed_ebs_volume: NotRequired[TaskManagedEbsVolumeConfigurationDict]
