from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterDaemonTaskDefinitionResponse(SdkBaseModel):
    daemon_task_definition_arn: Optional[str] = Field(default=UNSET, alias="daemonTaskDefinitionArn")
    """The full Amazon Resource Name (ARN) of the registered daemon task definition."""


class RegisterDaemonTaskDefinitionResponseDict(TypedDict):
    daemon_task_definition_arn: NotRequired[str]
