from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_managed_target_group import StatusManagedTargetGroupOrStr


class ManagedTargetGroup(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the target group."""

    status: StatusManagedTargetGroupOrStr
    """The status of the target group."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Information about why the target group is in the current status."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The Unix timestamp for when the target group was last updated."""

    health_check_path: str = Field(alias="healthCheckPath")
    """The destination for health checks on the targets."""

    health_check_port: int = Field(alias="healthCheckPort")
    """The port the load balancer uses when performing health checks on targets."""

    port: int
    """The port on which the targets receive traffic."""


class ManagedTargetGroupDict(TypedDict):
    arn: NotRequired[str]
    status: StatusManagedTargetGroupOrStr
    status_reason: NotRequired[str]
    updated_at: RFC3339DateTime
    health_check_path: str
    health_check_port: int
    port: int
