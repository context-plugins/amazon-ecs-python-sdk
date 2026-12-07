from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeDaemonTaskDefinitionRequest(SdkBaseModel):
    daemon_task_definition: str = Field(alias="daemonTaskDefinition")
    """The family for the latest ACTIVE revision, family and revision (family:revision) for a specific revision in the
    family, or full Amazon Resource Name (ARN) of the daemon task definition to describe."""


class DescribeDaemonTaskDefinitionRequestDict(TypedDict):
    daemon_task_definition: str
