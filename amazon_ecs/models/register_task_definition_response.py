from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict
from .task_definition import TaskDefinition, TaskDefinitionDict


class RegisterTaskDefinitionResponse(SdkBaseModel):
    task_definition: Optional[TaskDefinition] = Field(default=UNSET, alias="taskDefinition")
    tags: Optional[list[TagModel]] = UNSET
    """The list of tags associated with the task definition."""


class RegisterTaskDefinitionResponseDict(TypedDict):
    task_definition: NotRequired[TaskDefinitionDict]
    tags: NotRequired[list[TagModelDict]]
