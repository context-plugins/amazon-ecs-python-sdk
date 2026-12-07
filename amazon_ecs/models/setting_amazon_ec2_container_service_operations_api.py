from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_setting import NameSettingOrStr
from .enums.type_setting import TypeSettingOrStr


class SettingAmazonEc2ContainerServiceOperationsApi(SdkBaseModel):
    name: Optional[NameSettingOrStr] = UNSET
    """The Amazon ECS resource name."""

    value: Optional[str] = UNSET
    """Determines whether the account setting is on or off for the specified resource."""

    principal_arn: Optional[str] = Field(default=UNSET, alias="principalArn")
    """The ARN of the principal. It can be a user, role, or the root user. If this field is omitted, the authenticated
    user is assumed."""

    type_: Optional[TypeSettingOrStr] = Field(default=UNSET, alias="type")
    """Indicates whether Amazon Web Services manages the account setting, or if the user manages it. aws_managed account
    settings are read-only, as Amazon Web Services manages such on the customer's behalf. Currently, the
    guardDutyActivate account setting is the only one Amazon Web Services manages."""


class SettingAmazonEc2ContainerServiceOperationsApiDict(TypedDict):
    name: NotRequired[NameSettingOrStr]
    value: NotRequired[str]
    principal_arn: NotRequired[str]
    type_: NotRequired[TypeSettingOrStr]
