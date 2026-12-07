from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_pending import StatusPendingOrStr


class DaemonDeploymentSummary(SdkBaseModel):
    daemon_deployment_arn: Optional[str] = Field(default=UNSET, alias="daemonDeploymentArn")
    """The Amazon Resource Name (ARN) of the daemon deployment."""

    daemon_arn: Optional[str] = Field(default=UNSET, alias="daemonArn")
    """The Amazon Resource Name (ARN) of the daemon."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The Amazon Resource Name (ARN) of the cluster that hosts the daemon."""

    status: Optional[StatusPendingOrStr] = UNSET
    """The status of the daemon deployment."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Information about why the daemon deployment is in the current status."""

    target_daemon_revision_arn: Optional[str] = Field(default=UNSET, alias="targetDaemonRevisionArn")
    """The ARN of the daemon revision being deployed."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time the daemon deployment was created."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The time the daemon deployment started."""

    stopped_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="stoppedAt")
    """The time the daemon deployment stopped."""

    finished_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="finishedAt")
    """The time the daemon deployment finished."""


class DaemonDeploymentSummaryDict(TypedDict):
    daemon_deployment_arn: NotRequired[str]
    daemon_arn: NotRequired[str]
    cluster_arn: NotRequired[str]
    status: NotRequired[StatusPendingOrStr]
    status_reason: NotRequired[str]
    target_daemon_revision_arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    started_at: NotRequired[RFC3339DateTime]
    stopped_at: NotRequired[RFC3339DateTime]
    finished_at: NotRequired[RFC3339DateTime]
