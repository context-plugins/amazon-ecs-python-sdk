from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class ManagedScaling(SdkBaseModel):
    status: Optional[StatusOrStr] = UNSET
    """Determines whether to use managed scaling for the capacity provider."""

    target_capacity: Optional[int] = Field(default=UNSET, alias="targetCapacity")
    """The target capacity utilization as a percentage for the capacity provider. The specified value must be greater
    than 0 and less than or equal to 100. For example, if you want the capacity provider to maintain 10% spare capacity,
    then that means the utilization is 90%, so use a targetCapacity of 90. The default value of 100 percent results in
    the Amazon EC2 instances in your Auto Scaling group being completely used."""

    minimum_scaling_step_size: Optional[int] = Field(default=UNSET, alias="minimumScalingStepSize")
    """The minimum number of Amazon EC2 instances that Amazon ECS will scale out at one time. The scale in process is
    not affected by this parameter If this parameter is omitted, the default value of 1 is used. When additional
    capacity is required, Amazon ECS will scale up the minimum scaling step size even if the actual demand is less than
    the minimum scaling step size."""

    maximum_scaling_step_size: Optional[int] = Field(default=UNSET, alias="maximumScalingStepSize")
    """The maximum number of Amazon EC2 instances that Amazon ECS will scale out at one time. If this parameter is
    omitted, the default value of 10000 is used."""

    instance_warmup_period: Optional[int] = Field(default=UNSET, alias="instanceWarmupPeriod")
    """The period of time, in seconds, after a newly launched Amazon EC2 instance can contribute to CloudWatch metrics
    for Auto Scaling group. If this parameter is omitted, the default value of 300 seconds is used."""


class ManagedScalingDict(TypedDict):
    status: NotRequired[StatusOrStr]
    target_capacity: NotRequired[int]
    minimum_scaling_step_size: NotRequired[int]
    maximum_scaling_step_size: NotRequired[int]
    instance_warmup_period: NotRequired[int]
