from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task import Task, TaskDict


class StopTaskResponse(SdkBaseModel):
    task: Optional[Task] = UNSET


class StopTaskResponseDict(TypedDict):
    task: NotRequired[TaskDict]
