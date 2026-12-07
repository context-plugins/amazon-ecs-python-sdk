from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ProtectedTask(SdkBaseModel):
    task_arn: Optional[str] = Field(default=UNSET, alias="taskArn")
    """The task ARN."""

    protection_enabled: Optional[bool] = Field(default=UNSET, alias="protectionEnabled")
    """The protection status of the task. If scale-in protection is on for a task, the value is true. Otherwise, it is
    false."""

    expiration_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="expirationDate")
    """The epoch time when protection for the task will expire."""


class ProtectedTaskDict(TypedDict):
    task_arn: NotRequired[str]
    protection_enabled: NotRequired[bool]
    expiration_date: NotRequired[RFC3339DateTime]
