from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.iam import IamOrStr


class EfsAuthorizationConfig(SdkBaseModel):
    access_point_id: Optional[str] = Field(default=UNSET, alias="accessPointId")
    """The Amazon EFS access point ID to use. If an access point is specified, the root directory value specified in the
    EFSVolumeConfiguration must either be omitted or set to / which will enforce the path set on the EFS access point.
    If an access point is used, transit encryption must be on in the EFSVolumeConfiguration. For more information, see
    Working with Amazon EFS access points in the Amazon Elastic File System User Guide."""

    iam: Optional[IamOrStr] = UNSET
    """Determines whether to use the Amazon ECS task role defined in a task definition when mounting the Amazon EFS file
    system. If it is turned on, transit encryption must be turned on in the EFSVolumeConfiguration. If this parameter is
    omitted, the default value of DISABLED is used. For more information, see Using Amazon EFS access points in the
    Amazon Elastic Container Service Developer Guide."""


class EfsAuthorizationConfigDict(TypedDict):
    access_point_id: NotRequired[str]
    iam: NotRequired[IamOrStr]
