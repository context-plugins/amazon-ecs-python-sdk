from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failure_model import FailureModel, FailureModelDict
from .task import Task, TaskDict


class DescribeTasksResponse(SdkBaseModel):
    tasks: Optional[list[Task]] = UNSET
    """The list of tasks."""

    failures: Optional[list[FailureModel]] = UNSET
    """Any failures associated with the call."""


class DescribeTasksResponseDict(TypedDict):
    tasks: NotRequired[list[TaskDict]]
    failures: NotRequired[list[FailureModelDict]]
