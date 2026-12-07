from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3FilesVolumeConfiguration(SdkBaseModel):
    file_system_arn: str = Field(alias="fileSystemArn")
    """The full ARN of the S3 Files file system to mount."""

    root_directory: Optional[str] = Field(default=UNSET, alias="rootDirectory")
    """The directory within the Amazon S3 Files file system to mount as the root directory. If this parameter is
    omitted, the root of the Amazon S3 Files file system will be used. Specifying / will have the same effect as
    omitting this parameter. If a S3 Files access point is specified in the accessPointArn, the root directory parameter
    must either be omitted or set to / which will enforce the path set on the S3 Files access point."""

    transit_encryption_port: Optional[int] = Field(default=UNSET, alias="transitEncryptionPort")
    """The port to use for sending encrypted data between the ECS host and the S3 Files file system. If you do not
    specify a transit encryption port, it will use the port selection strategy that the Amazon S3 Files mount helper
    uses. For more information, see S3 Files mount helper."""

    access_point_arn: Optional[str] = Field(default=UNSET, alias="accessPointArn")
    """The full ARN of the S3 Files access point to use. If an access point is specified, the root directory value
    specified in the S3FilesVolumeConfiguration must either be omitted or set to / which will enforce the path set on
    the S3 Files access point. For more information, see Creating S3 Files access points."""


class S3FilesVolumeConfigurationDict(TypedDict):
    file_system_arn: str
    root_directory: NotRequired[str]
    transit_encryption_port: NotRequired[int]
    access_point_arn: NotRequired[str]
