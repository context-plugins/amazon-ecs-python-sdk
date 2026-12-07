from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daemon_deployment_capacity_provider import DaemonDeploymentCapacityProvider, DaemonDeploymentCapacityProviderDict


class DaemonDeploymentRevisionDetail(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the daemon revision."""

    capacity_providers: Optional[list[DaemonDeploymentCapacityProvider]] = Field(
        default=UNSET, alias="capacityProviders"
    )
    """The capacity providers associated with this daemon revision during the deployment."""

    total_running_instance_count: Optional[int] = Field(default=UNSET, alias="totalRunningInstanceCount")
    """The total number of instances running daemon tasks for this revision."""

    total_without_daemon_instance_count: Optional[int] = Field(default=UNSET, alias="totalWithoutDaemonInstanceCount")
    """The total number of instances running without the daemon task for this revision, across all capacity providers.
    These instances aren't included in totalRunningInstanceCount."""

    total_draining_instance_count: Optional[int] = Field(default=UNSET, alias="totalDrainingInstanceCount")
    """The total number of instances being drained for this revision during the deployment."""


class DaemonDeploymentRevisionDetailDict(TypedDict):
    arn: NotRequired[str]
    capacity_providers: NotRequired[list[DaemonDeploymentCapacityProviderDict]]
    total_running_instance_count: NotRequired[int]
    total_without_daemon_instance_count: NotRequired[int]
    total_draining_instance_count: NotRequired[int]
