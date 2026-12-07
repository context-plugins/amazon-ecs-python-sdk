from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .efs_authorization_config import EfsAuthorizationConfig, EfsAuthorizationConfigDict
from .enums.transit_encryption import TransitEncryptionOrStr


class EfsVolumeConfiguration(SdkBaseModel):
    file_system_id: str = Field(alias="fileSystemId")
    """The Amazon EFS file system ID to use."""

    root_directory: Optional[str] = Field(default=UNSET, alias="rootDirectory")
    """The directory within the Amazon EFS file system to mount as the root directory inside the host. If this parameter
    is omitted, the root of the Amazon EFS volume will be used. Specifying / will have the same effect as omitting this
    parameter. If an EFS access point is specified in the authorizationConfig, the root directory parameter must either
    be omitted or set to / which will enforce the path set on the EFS access point."""

    transit_encryption: Optional[TransitEncryptionOrStr] = Field(default=UNSET, alias="transitEncryption")
    """Determines whether to use encryption for Amazon EFS data in transit between the Amazon ECS host and the Amazon
    EFS server. Transit encryption must be turned on if Amazon EFS IAM authorization is used. If this parameter is
    omitted, the default value of DISABLED is used. For more information, see Encrypting data in transit in the Amazon
    Elastic File System User Guide."""

    transit_encryption_port: Optional[int] = Field(default=UNSET, alias="transitEncryptionPort")
    """The port to use when sending encrypted data between the Amazon ECS host and the Amazon EFS server. If you do not
    specify a transit encryption port, it will use the port selection strategy that the Amazon EFS mount helper uses.
    For more information, see EFS mount helper in the Amazon Elastic File System User Guide."""

    authorization_config: Optional[EfsAuthorizationConfig] = Field(default=UNSET, alias="authorizationConfig")


class EfsVolumeConfigurationDict(TypedDict):
    file_system_id: str
    root_directory: NotRequired[str]
    transit_encryption: NotRequired[TransitEncryptionOrStr]
    transit_encryption_port: NotRequired[int]
    authorization_config: NotRequired[EfsAuthorizationConfigDict]
