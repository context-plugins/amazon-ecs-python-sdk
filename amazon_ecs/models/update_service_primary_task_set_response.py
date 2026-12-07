from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_set import TaskSet, TaskSetDict


class UpdateServicePrimaryTaskSetResponse(SdkBaseModel):
    task_set: Optional[TaskSet] = Field(default=UNSET, alias="taskSet")


class UpdateServicePrimaryTaskSetResponseDict(TypedDict):
    task_set: NotRequired[TaskSetDict]
