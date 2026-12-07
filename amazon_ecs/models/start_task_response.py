from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failure_model import FailureModel, FailureModelDict
from .task import Task, TaskDict


class StartTaskResponse(SdkBaseModel):
    tasks: Optional[list[Task]] = UNSET
    """A full description of the tasks that were started. Each task that was successfully placed on your container
    instances is described."""

    failures: Optional[list[FailureModel]] = UNSET
    """Any failures associated with the call."""


class StartTaskResponseDict(TypedDict):
    tasks: NotRequired[list[TaskDict]]
    failures: NotRequired[list[FailureModelDict]]
