from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DaemonDeploymentCapacityProvider(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the capacity provider."""

    running_instance_count: Optional[int] = Field(default=UNSET, alias="runningInstanceCount")
    """The number of instances running daemon tasks on this capacity provider."""

    without_daemon_instance_count: Optional[int] = Field(default=UNSET, alias="withoutDaemonInstanceCount")
    """The number of instances on this capacity provider that are running without the daemon task. This applies to
    daemons that aren't critical, where the instance remains available for your other tasks even if the daemon task
    can't start or stops. These instances aren't included in runningInstanceCount."""

    draining_instance_count: Optional[int] = Field(default=UNSET, alias="drainingInstanceCount")
    """The number of instances being drained on this capacity provider during the deployment."""


class DaemonDeploymentCapacityProviderDict(TypedDict):
    arn: NotRequired[str]
    running_instance_count: NotRequired[int]
    without_daemon_instance_count: NotRequired[int]
    draining_instance_count: NotRequired[int]
