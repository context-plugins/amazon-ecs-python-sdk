from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name import NameOrStr


class DeleteAccountSettingRequest(SdkBaseModel):
    name: NameOrStr
    """The resource name to disable the account setting for. If serviceLongArnFormat is specified, the ARN for your
    Amazon ECS services is affected. If taskLongArnFormat is specified, the ARN and resource ID for your Amazon ECS
    tasks is affected. If containerInstanceLongArnFormat is specified, the ARN and resource ID for your Amazon ECS
    container instances is affected. If awsvpcTrunking is specified, the ENI limit for your Amazon ECS container
    instances is affected."""

    principal_arn: Optional[str] = Field(default=UNSET, alias="principalArn")
    """The Amazon Resource Name (ARN) of the principal. It can be a user, role, or the root user. If you specify the
    root user, it disables the account setting for all users, roles, and the root user of the account unless a user or
    role explicitly overrides these settings. If this field is omitted, the setting is changed only for the
    authenticated user. In order to use this parameter, you must be the root user, or the principal."""


class DeleteAccountSettingRequestDict(TypedDict):
    name: NameOrStr
    principal_arn: NotRequired[str]
