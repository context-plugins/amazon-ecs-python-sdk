from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DaemonCapacityProvider(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the capacity provider."""

    running_count: Optional[int] = Field(default=UNSET, alias="runningCount")
    """The number of daemon tasks running on this capacity provider."""

    without_daemon_count: Optional[int] = Field(default=UNSET, alias="withoutDaemonCount")
    """The number of instances on this capacity provider that are running without the daemon task. This applies to
    daemons that aren't critical, where the instance remains available for your other tasks even if the daemon task
    can't start or stops. These instances aren't included in runningCount."""


class DaemonCapacityProviderDict(TypedDict):
    arn: NotRequired[str]
    running_count: NotRequired[int]
    without_daemon_count: NotRequired[int]
