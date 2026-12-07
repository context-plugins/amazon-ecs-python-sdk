from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .daemon_circuit_breaker import DaemonCircuitBreaker, DaemonCircuitBreakerDict
from .daemon_deployment_alarms import DaemonDeploymentAlarms, DaemonDeploymentAlarmsDict
from .daemon_deployment_configuration import DaemonDeploymentConfiguration, DaemonDeploymentConfigurationDict
from .daemon_deployment_revision_detail import DaemonDeploymentRevisionDetail, DaemonDeploymentRevisionDetailDict
from .daemon_rollback import DaemonRollback, DaemonRollbackDict
from .enums.status_pending import StatusPendingOrStr


class DaemonDeployment(SdkBaseModel):
    daemon_deployment_arn: Optional[str] = Field(default=UNSET, alias="daemonDeploymentArn")
    """The Amazon Resource Name (ARN) of the daemon deployment."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The Amazon Resource Name (ARN) of the cluster that hosts the daemon."""

    status: Optional[StatusPendingOrStr] = UNSET
    """The status of the daemon deployment."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Information about why the daemon deployment is in the current status."""

    target_daemon_revision: Optional[DaemonDeploymentRevisionDetail] = Field(
        default=UNSET, alias="targetDaemonRevision"
    )
    source_daemon_revisions: Optional[list[DaemonDeploymentRevisionDetail]] = Field(
        default=UNSET, alias="sourceDaemonRevisions"
    )
    """The currently deployed daemon revisions that are being replaced."""

    circuit_breaker: Optional[DaemonCircuitBreaker] = Field(default=UNSET, alias="circuitBreaker")
    alarms: Optional[DaemonDeploymentAlarms] = UNSET
    rollback: Optional[DaemonRollback] = UNSET
    deployment_configuration: Optional[DaemonDeploymentConfiguration] = Field(
        default=UNSET, alias="deploymentConfiguration"
    )
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time the daemon deployment was created. The format is yyyy-MM-dd HH:mm:ss.SSSSSS."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The time the daemon deployment started. The format is yyyy-MM-dd HH:mm:ss.SSSSSS."""

    stopped_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="stoppedAt")
    """The time the daemon deployment stopped. The format is yyyy-MM-dd HH:mm:ss.SSSSSS."""

    finished_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="finishedAt")
    """The time the daemon deployment finished. The format is yyyy-MM-dd HH:mm:ss.SSSSSS."""


class DaemonDeploymentDict(TypedDict):
    daemon_deployment_arn: NotRequired[str]
    cluster_arn: NotRequired[str]
    status: NotRequired[StatusPendingOrStr]
    status_reason: NotRequired[str]
    target_daemon_revision: NotRequired[DaemonDeploymentRevisionDetailDict]
    source_daemon_revisions: NotRequired[list[DaemonDeploymentRevisionDetailDict]]
    circuit_breaker: NotRequired[DaemonCircuitBreakerDict]
    alarms: NotRequired[DaemonDeploymentAlarmsDict]
    rollback: NotRequired[DaemonRollbackDict]
    deployment_configuration: NotRequired[DaemonDeploymentConfigurationDict]
    created_at: NotRequired[RFC3339DateTime]
    started_at: NotRequired[RFC3339DateTime]
    stopped_at: NotRequired[RFC3339DateTime]
    finished_at: NotRequired[RFC3339DateTime]
