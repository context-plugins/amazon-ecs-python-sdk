from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .task_definition import TaskDefinition, TaskDefinitionDict


class DeregisterTaskDefinitionResponse(SdkBaseModel):
    task_definition: Optional[TaskDefinition] = Field(default=UNSET, alias="taskDefinition")


class DeregisterTaskDefinitionResponseDict(TypedDict):
    task_definition: NotRequired[TaskDefinitionDict]
