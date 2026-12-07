from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_service_deployment_brief import StatusServiceDeploymentBriefOrStr


class ServiceDeploymentBrief(SdkBaseModel):
    service_deployment_arn: Optional[str] = Field(default=UNSET, alias="serviceDeploymentArn")
    """The ARN of the service deployment."""

    service_arn: Optional[str] = Field(default=UNSET, alias="serviceArn")
    """The ARN of the service for this service deployment."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The ARN of the cluster that hosts the service."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The time that the service deployment statred. The format is yyyy-MM-dd HH:mm:ss.SSSSSS."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time that the service deployment was created. The format is yyyy-MM-dd HH:mm:ss.SSSSSS."""

    finished_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="finishedAt")
    """The time that the service deployment completed. The format is yyyy-MM-dd HH:mm:ss.SSSSSS."""

    target_service_revision_arn: Optional[str] = Field(default=UNSET, alias="targetServiceRevisionArn")
    """The ARN of the service revision being deplyed."""

    status: Optional[StatusServiceDeploymentBriefOrStr] = UNSET
    """The status of the service deployment"""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Information about why the service deployment is in the current status. For example, the circuit breaker detected
    a deployment failure."""


class ServiceDeploymentBriefDict(TypedDict):
    service_deployment_arn: NotRequired[str]
    service_arn: NotRequired[str]
    cluster_arn: NotRequired[str]
    started_at: NotRequired[RFC3339DateTime]
    created_at: NotRequired[RFC3339DateTime]
    finished_at: NotRequired[RFC3339DateTime]
    target_service_revision_arn: NotRequired[str]
    status: NotRequired[StatusServiceDeploymentBriefOrStr]
    status_reason: NotRequired[str]
