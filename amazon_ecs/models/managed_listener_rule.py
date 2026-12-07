from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_managed_listener_rule import StatusManagedListenerRuleOrStr


class ManagedListenerRule(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the load balancer listener rule."""

    status: StatusManagedListenerRuleOrStr
    """The status of the load balancer listener rule."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Information about why the load balancer listener rule is in the current status."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The Unix timestamp for when this listener rule was most recently updated."""


class ManagedListenerRuleDict(TypedDict):
    arn: NotRequired[str]
    status: StatusManagedListenerRuleOrStr
    status_reason: NotRequired[str]
    updated_at: RFC3339DateTime
