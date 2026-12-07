from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failure_model import FailureModel, FailureModelDict
from .task_set import TaskSet, TaskSetDict


class DescribeTaskSetsResponse(SdkBaseModel):
    task_sets: Optional[list[TaskSet]] = Field(default=UNSET, alias="taskSets")
    """The list of task sets described."""

    failures: Optional[list[FailureModel]] = UNSET
    """Any failures associated with the call."""


class DescribeTaskSetsResponseDict(TypedDict):
    task_sets: NotRequired[list[TaskSetDict]]
    failures: NotRequired[list[FailureModelDict]]
