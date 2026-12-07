from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.auto_scaling_metric import AutoScalingMetricOrStr


class ExpressGatewayScalingTarget(SdkBaseModel):
    min_task_count: Optional[int] = Field(default=UNSET, alias="minTaskCount")
    """The minimum number of tasks to run in the Express service."""

    max_task_count: Optional[int] = Field(default=UNSET, alias="maxTaskCount")
    """The maximum number of tasks to run in the Express service."""

    auto_scaling_metric: Optional[AutoScalingMetricOrStr] = Field(default=UNSET, alias="autoScalingMetric")
    """The metric used for auto-scaling decisions. The default metric used for an Express service is CPUUtilization."""

    auto_scaling_target_value: Optional[int] = Field(default=UNSET, alias="autoScalingTargetValue")
    """The target value for the auto-scaling metric. The default value for an Express service is 60."""


class ExpressGatewayScalingTargetDict(TypedDict):
    min_task_count: NotRequired[int]
    max_task_count: NotRequired[int]
    auto_scaling_metric: NotRequired[AutoScalingMetricOrStr]
    auto_scaling_target_value: NotRequired[int]
