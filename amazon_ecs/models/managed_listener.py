from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_managed_listener import StatusManagedListenerOrStr


class ManagedListener(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the load balancer listener."""

    status: StatusManagedListenerOrStr
    """The status of the load balancer listener."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Informaion about why the load balancer listener is in the current status."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The Unix timestamp for when this listener was most recently updated."""


class ManagedListenerDict(TypedDict):
    arn: NotRequired[str]
    status: StatusManagedListenerOrStr
    status_reason: NotRequired[str]
    updated_at: RFC3339DateTime
