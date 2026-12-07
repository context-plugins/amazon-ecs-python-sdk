from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteDaemonTaskDefinitionResponse(SdkBaseModel):
    daemon_task_definition_arn: Optional[str] = Field(default=UNSET, alias="daemonTaskDefinitionArn")
    """The full Amazon Resource Name (ARN) of the deleted daemon task definition."""


class DeleteDaemonTaskDefinitionResponseDict(TypedDict):
    daemon_task_definition_arn: NotRequired[str]
