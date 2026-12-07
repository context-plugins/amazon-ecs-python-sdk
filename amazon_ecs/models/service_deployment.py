from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .deployment_configuration import DeploymentConfiguration, DeploymentConfigurationDict
from .deployment_lifecycle_hook_detail import DeploymentLifecycleHookDetail, DeploymentLifecycleHookDetailDict
from .enums.lifecycle_stage_service_deployment import LifecycleStageServiceDeploymentOrStr
from .enums.status_service_deployment import StatusServiceDeploymentOrStr
from .rollback import Rollback, RollbackDict
from .service_deployment_alarms import ServiceDeploymentAlarms, ServiceDeploymentAlarmsDict
from .service_deployment_circuit_breaker import ServiceDeploymentCircuitBreaker, ServiceDeploymentCircuitBreakerDict
from .service_revision_summary import ServiceRevisionSummary, ServiceRevisionSummaryDict


class ServiceDeployment(SdkBaseModel):
    service_deployment_arn: Optional[str] = Field(default=UNSET, alias="serviceDeploymentArn")
    """The ARN of the service deployment."""

    service_arn: Optional[str] = Field(default=UNSET, alias="serviceArn")
    """The ARN of the service for this service deployment."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The ARN of the cluster that hosts the service."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time the service deployment was created. The format is yyyy-MM-dd HH:mm:ss.SSSSSS."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The time the service deployment statred. The format is yyyy-MM-dd HH:mm:ss.SSSSSS."""

    finished_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="finishedAt")
    """The time the service deployment finished. The format is yyyy-MM-dd HH:mm:ss.SSSSSS."""

    stopped_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="stoppedAt")
    """The time the service deployment stopped. The format is yyyy-MM-dd HH:mm:ss.SSSSSS. The service deployment stops
    when any of the following actions happen: A user manually stops the deployment The rollback option is not in use for
    the failure detection mechanism (the circuit breaker or alarm-based) and the service fails."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The time that the service deployment was last updated. The format is yyyy-MM-dd HH:mm:ss.SSSSSS."""

    source_service_revisions: Optional[list[ServiceRevisionSummary]] = Field(
        default=UNSET, alias="sourceServiceRevisions"
    )
    """The currently deployed workload configuration."""

    target_service_revision: Optional[ServiceRevisionSummary] = Field(default=UNSET, alias="targetServiceRevision")
    status: Optional[StatusServiceDeploymentOrStr] = UNSET
    """The service deployment state."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Information about why the service deployment is in the current status. For example, the circuit breaker detected
    a failure."""

    lifecycle_stage: Optional[LifecycleStageServiceDeploymentOrStr] = Field(default=UNSET, alias="lifecycleStage")
    """The current lifecycle stage of the deployment. Possible values include: RECONCILE_SERVICE The reconciliation
    stage that only happens when you start a new service deployment with more than 1 service revision in an ACTIVE
    state. PRE_SCALE_UP The green service revision has not started. The blue service revision is handling 100% of the
    production traffic. There is no test traffic. SCALE_UP The stage when the green service revision scales up to 100%
    and launches new tasks. The green service revision is not serving any traffic at this point. POST_SCALE_UP The green
    service revision has started. The"""

    lifecycle_hook_details: Optional[list[DeploymentLifecycleHookDetail]] = Field(
        default=UNSET, alias="lifecycleHookDetails"
    )
    """The details of the lifecycle hooks for the current service deployment."""

    deployment_configuration: Optional[DeploymentConfiguration] = Field(default=UNSET, alias="deploymentConfiguration")
    rollback: Optional[Rollback] = UNSET
    deployment_circuit_breaker: Optional[ServiceDeploymentCircuitBreaker] = Field(
        default=UNSET, alias="deploymentCircuitBreaker"
    )
    alarms: Optional[ServiceDeploymentAlarms] = UNSET


class ServiceDeploymentDict(TypedDict):
    service_deployment_arn: NotRequired[str]
    service_arn: NotRequired[str]
    cluster_arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    started_at: NotRequired[RFC3339DateTime]
    finished_at: NotRequired[RFC3339DateTime]
    stopped_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    source_service_revisions: NotRequired[list[ServiceRevisionSummaryDict]]
    target_service_revision: NotRequired[ServiceRevisionSummaryDict]
    status: NotRequired[StatusServiceDeploymentOrStr]
    status_reason: NotRequired[str]
    lifecycle_stage: NotRequired[LifecycleStageServiceDeploymentOrStr]
    lifecycle_hook_details: NotRequired[list[DeploymentLifecycleHookDetailDict]]
    deployment_configuration: NotRequired[DeploymentConfigurationDict]
    rollback: NotRequired[RollbackDict]
    deployment_circuit_breaker: NotRequired[ServiceDeploymentCircuitBreakerDict]
    alarms: NotRequired[ServiceDeploymentAlarmsDict]
