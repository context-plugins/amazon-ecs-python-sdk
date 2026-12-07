from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_managed_security_group import StatusManagedSecurityGroupOrStr


class ManagedSecurityGroup(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the security group."""

    status: StatusManagedSecurityGroupOrStr
    """The status of the security group."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Information about why the security group is in the current status."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The Unix timestamp for when the security group was last updated."""


class ManagedSecurityGroupDict(TypedDict):
    arn: NotRequired[str]
    status: StatusManagedSecurityGroupOrStr
    status_reason: NotRequired[str]
    updated_at: RFC3339DateTime
