from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_managed_log_group import StatusManagedLogGroupOrStr


class ManagedLogGroup(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the Cloudwatch Log Group associated with the Express service."""

    status: StatusManagedLogGroupOrStr
    """The status of the Cloudwatch LogGroup."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Information about why the Cloudwatch LogGroup is in the current status."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The Unix timestamp for when the Cloudwatch LogGroup was last updated"""

    log_group_name: str = Field(alias="logGroupName")
    """The name of the Cloudwatch Log Group associated with the Express service."""


class ManagedLogGroupDict(TypedDict):
    arn: NotRequired[str]
    status: StatusManagedLogGroupOrStr
    status_reason: NotRequired[str]
    updated_at: RFC3339DateTime
    log_group_name: str
