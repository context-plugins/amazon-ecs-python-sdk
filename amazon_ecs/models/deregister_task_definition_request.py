from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeregisterTaskDefinitionRequest(SdkBaseModel):
    task_definition: str = Field(alias="taskDefinition")
    """The family and revision (family:revision) or full Amazon Resource Name (ARN) of the task definition to
    deregister. You must specify a revision."""


class DeregisterTaskDefinitionRequestDict(TypedDict):
    task_definition: str
