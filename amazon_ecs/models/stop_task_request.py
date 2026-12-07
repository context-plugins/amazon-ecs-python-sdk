from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StopTaskRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster that hosts the task to stop. If you do not
    specify a cluster, the default cluster is assumed."""

    task: str
    """Thefull Amazon Resource Name (ARN) of the task."""

    reason: Optional[str] = UNSET
    """An optional message specified when a task is stopped. For example, if you're using a custom scheduler, you can
    use this parameter to specify the reason for stopping the task here, and the message appears in subsequent
    DescribeTasks&gt; API operations on this task."""


class StopTaskRequestDict(TypedDict):
    cluster: NotRequired[str]
    task: str
    reason: NotRequired[str]
