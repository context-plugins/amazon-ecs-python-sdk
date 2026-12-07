from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daemon_task_definition import DaemonTaskDefinition, DaemonTaskDefinitionDict


class DescribeDaemonTaskDefinitionResponse(SdkBaseModel):
    daemon_task_definition: Optional[DaemonTaskDefinition] = Field(default=UNSET, alias="daemonTaskDefinition")


class DescribeDaemonTaskDefinitionResponseDict(TypedDict):
    daemon_task_definition: NotRequired[DaemonTaskDefinitionDict]
