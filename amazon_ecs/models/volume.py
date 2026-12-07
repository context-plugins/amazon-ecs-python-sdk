from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .docker_volume_configuration import DockerVolumeConfiguration, DockerVolumeConfigurationDict
from .efs_volume_configuration import EfsVolumeConfiguration, EfsVolumeConfigurationDict
from .f_sx_windows_file_server_volume_configuration import (
    FSxWindowsFileServerVolumeConfiguration,
    FSxWindowsFileServerVolumeConfigurationDict,
)
from .host_volume_properties import HostVolumeProperties, HostVolumePropertiesDict
from .s3_files_volume_configuration import S3FilesVolumeConfiguration, S3FilesVolumeConfigurationDict


class Volume(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the volume. Up to 255 letters (uppercase and lowercase), numbers, underscores, and hyphens are
    allowed. When using a volume configured at launch, the name is required and must also be specified as the volume
    name in the ServiceVolumeConfiguration or TaskVolumeConfiguration parameter when creating your service or standalone
    task. For all other types of volumes, this name is referenced in the sourceVolume parameter of the mountPoints
    object in the container definition. When a volume is using the efsVolumeConfiguration, the name is required. When a
    volume is using the s3filesVolumeCon"""

    host: Optional[HostVolumeProperties] = UNSET
    docker_volume_configuration: Optional[DockerVolumeConfiguration] = Field(
        default=UNSET, alias="dockerVolumeConfiguration"
    )
    efs_volume_configuration: Optional[EfsVolumeConfiguration] = Field(default=UNSET, alias="efsVolumeConfiguration")
    s3files_volume_configuration: Optional[S3FilesVolumeConfiguration] = Field(
        default=UNSET, alias="s3filesVolumeConfiguration"
    )
    fsx_windows_file_server_volume_configuration: Optional[FSxWindowsFileServerVolumeConfiguration] = Field(
        default=UNSET, alias="fsxWindowsFileServerVolumeConfiguration"
    )
    configured_at_launch: Optional[bool] = Field(default=UNSET, alias="configuredAtLaunch")
    """Indicates whether the volume should be configured at launch time. This is used to create Amazon EBS volumes for
    standalone tasks or tasks created as part of a service. Each task definition revision may only have one volume
    configured at launch in the volume configuration. To configure a volume at launch time, use this task definition
    revision and specify a volumeConfigurations object when calling the CreateService, UpdateService, RunTask or
    StartTask APIs."""


class VolumeDict(TypedDict):
    name: NotRequired[str]
    host: NotRequired[HostVolumePropertiesDict]
    docker_volume_configuration: NotRequired[DockerVolumeConfigurationDict]
    efs_volume_configuration: NotRequired[EfsVolumeConfigurationDict]
    s3files_volume_configuration: NotRequired[S3FilesVolumeConfigurationDict]
    fsx_windows_file_server_volume_configuration: NotRequired[FSxWindowsFileServerVolumeConfigurationDict]
    configured_at_launch: NotRequired[bool]
