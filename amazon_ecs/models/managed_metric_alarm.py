from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_managed_metric_alarm import StatusManagedMetricAlarmOrStr


class ManagedMetricAlarm(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the CloudWatch metric alarm."""

    status: StatusManagedMetricAlarmOrStr
    """The status of the CloudWatch metric alarm."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Information about why the CloudWatch metric alarm is in the current status."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The Unix timestamp for when the CloudWatch metric alarm was last updated."""


class ManagedMetricAlarmDict(TypedDict):
    arn: NotRequired[str]
    status: StatusManagedMetricAlarmOrStr
    status_reason: NotRequired[str]
    updated_at: RFC3339DateTime
