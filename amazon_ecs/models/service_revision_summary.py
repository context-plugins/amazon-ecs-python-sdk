from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceRevisionSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the service revision."""

    requested_task_count: Optional[int] = Field(default=UNSET, alias="requestedTaskCount")
    """The number of requested tasks for the service revision."""

    running_task_count: Optional[int] = Field(default=UNSET, alias="runningTaskCount")
    """The number of running tasks for the service revision."""

    pending_task_count: Optional[int] = Field(default=UNSET, alias="pendingTaskCount")
    """The number of pending tasks for the service revision."""

    requested_test_traffic_weight: Optional[float] = Field(default=UNSET, alias="requestedTestTrafficWeight")
    """The percentage of test traffic that is directed to this service revision. This value represents a snapshot of the
    traffic distribution and may not reflect real-time changes during active deployments. Valid values are 0.0 to
    100.0."""

    requested_production_traffic_weight: Optional[float] = Field(
        default=UNSET, alias="requestedProductionTrafficWeight"
    )
    """The percentage of production traffic that is directed to this service revision. This value represents a snapshot
    of the traffic distribution and may not reflect real-time changes during active deployments. Valid values are 0.0 to
    100.0."""


class ServiceRevisionSummaryDict(TypedDict):
    arn: NotRequired[str]
    requested_task_count: NotRequired[int]
    running_task_count: NotRequired[int]
    pending_task_count: NotRequired[int]
    requested_test_traffic_weight: NotRequired[float]
    requested_production_traffic_weight: NotRequired[float]
