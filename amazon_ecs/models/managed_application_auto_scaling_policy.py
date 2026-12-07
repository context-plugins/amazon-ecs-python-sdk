from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_managed_application_auto_scaling_policy import StatusManagedApplicationAutoScalingPolicyOrStr


class ManagedApplicationAutoScalingPolicy(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the Application Auto Scaling policy associated with the Express service."""

    status: StatusManagedApplicationAutoScalingPolicyOrStr
    """The status of Application Auto Scaling policy creation."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Information about why the Application Auto Scaling policy is in the current status."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The Unix timestamp for when the Application Auto Scaling policy was last updated."""

    policy_type: str = Field(alias="policyType")
    """The type of Application Auto Scaling policy associated with the Express service. Valid values are
    TargetTrackingScaling, StepScaling, and PredictiveScaling."""

    target_value: float = Field(alias="targetValue")
    """The target value for the auto scaling metric."""

    metric: str
    """The metric used for auto scaling decisions. The available metrics are ECSServiceAverageCPUUtilization,
    ECSServiceAverageMemoryUtilization, and ALBRequestCOuntPerTarget."""


class ManagedApplicationAutoScalingPolicyDict(TypedDict):
    arn: NotRequired[str]
    status: StatusManagedApplicationAutoScalingPolicyOrStr
    status_reason: NotRequired[str]
    updated_at: RFC3339DateTime
    policy_type: str
    target_value: float
    metric: str
