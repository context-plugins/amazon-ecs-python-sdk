from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExecuteCommandRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) or short name of the cluster the task is running in. If you do not specify a
    cluster, the default cluster is assumed."""

    container: Optional[str] = UNSET
    """The name of the container to execute the command on. A container name only needs to be specified for tasks
    containing multiple containers."""

    command: str
    """The command to run on the container."""

    interactive: bool
    """Use this flag to run your command in interactive mode."""

    task: str
    """The Amazon Resource Name (ARN) or ID of the task the container is part of."""


class ExecuteCommandRequestDict(TypedDict):
    cluster: NotRequired[str]
    container: NotRequired[str]
    command: str
    interactive: bool
    task: str
