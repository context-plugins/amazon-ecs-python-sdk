from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_managed_scalable_target import StatusManagedScalableTargetOrStr


class ManagedScalableTarget(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the scalable target."""

    status: StatusManagedScalableTargetOrStr
    """The status of the scalable target."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Information about why the scalable target is in the current status."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The Unix timestamp for when the target was most recently updated."""

    min_capacity: int = Field(alias="minCapacity")
    """The minimum value to scale to in response to a scale-in activity."""

    max_capacity: int = Field(alias="maxCapacity")
    """The maximum value to scale to in response to a scale-out activity."""


class ManagedScalableTargetDict(TypedDict):
    arn: NotRequired[str]
    status: StatusManagedScalableTargetOrStr
    status_reason: NotRequired[str]
    updated_at: RFC3339DateTime
    min_capacity: int
    max_capacity: int
