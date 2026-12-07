from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDaemonTaskDefinitionRequest(SdkBaseModel):
    daemon_task_definition: str = Field(alias="daemonTaskDefinition")
    """The family and revision (family:revision) or full Amazon Resource Name (ARN) of the daemon task definition to
    delete."""


class DeleteDaemonTaskDefinitionRequestDict(TypedDict):
    daemon_task_definition: str
