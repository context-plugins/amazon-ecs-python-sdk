from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failure_model import FailureModel, FailureModelDict
from .task_definition import TaskDefinition, TaskDefinitionDict


class DeleteTaskDefinitionsResponse(SdkBaseModel):
    task_definitions: Optional[list[TaskDefinition]] = Field(default=UNSET, alias="taskDefinitions")
    """The list of deleted task definitions."""

    failures: Optional[list[FailureModel]] = UNSET
    """Any failures associated with the call."""


class DeleteTaskDefinitionsResponseDict(TypedDict):
    task_definitions: NotRequired[list[TaskDefinitionDict]]
    failures: NotRequired[list[FailureModelDict]]
