from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteTaskDefinitionsRequest(SdkBaseModel):
    task_definitions: list[str] = Field(alias="taskDefinitions")
    """The family and revision (family:revision) or full Amazon Resource Name (ARN) of the task definition to delete.
    You must specify a revision. You can specify up to 10 task definitions as a comma separated list."""


class DeleteTaskDefinitionsRequestDict(TypedDict):
    task_definitions: list[str]
