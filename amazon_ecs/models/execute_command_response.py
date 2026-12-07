from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session import Session, SessionDict


class ExecuteCommandResponse(SdkBaseModel):
    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The Amazon Resource Name (ARN) of the cluster."""

    container_arn: Optional[str] = Field(default=UNSET, alias="containerArn")
    """The Amazon Resource Name (ARN) of the container."""

    container_name: Optional[str] = Field(default=UNSET, alias="containerName")
    """The name of the container."""

    interactive: Optional[bool] = UNSET
    """Determines whether the execute command session is running in interactive mode. Amazon ECS only supports
    initiating interactive sessions, so you must specify true for this value."""

    session: Optional[Session] = UNSET
    task_arn: Optional[str] = Field(default=UNSET, alias="taskArn")
    """The Amazon Resource Name (ARN) of the task."""


class ExecuteCommandResponseDict(TypedDict):
    cluster_arn: NotRequired[str]
    container_arn: NotRequired[str]
    container_name: NotRequired[str]
    interactive: NotRequired[bool]
    session: NotRequired[SessionDict]
    task_arn: NotRequired[str]
