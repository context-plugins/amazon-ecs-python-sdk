from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceCurrentRevisionSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the current service revision."""

    requested_task_count: Optional[int] = Field(default=UNSET, alias="requestedTaskCount")
    """The number of requested tasks in the current service revision"""

    running_task_count: Optional[int] = Field(default=UNSET, alias="runningTaskCount")
    """The number of running tasks of the current service revision"""

    pending_task_count: Optional[int] = Field(default=UNSET, alias="pendingTaskCount")
    """The number of pending tasks in the current service revision"""


class ServiceCurrentRevisionSummaryDict(TypedDict):
    arn: NotRequired[str]
    requested_task_count: NotRequired[int]
    running_task_count: NotRequired[int]
    pending_task_count: NotRequired[int]
