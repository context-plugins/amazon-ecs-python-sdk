from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .daemon_revision_detail import DaemonRevisionDetail, DaemonRevisionDetailDict
from .enums.status_amazon_ec2_container_service_daemon_api import StatusAmazonEc2ContainerServiceDaemonApiOrStr


class DaemonDetail(SdkBaseModel):
    daemon_arn: Optional[str] = Field(default=UNSET, alias="daemonArn")
    """The Amazon Resource Name (ARN) of the daemon."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The Amazon Resource Name (ARN) of the cluster that the daemon is running in."""

    status: Optional[StatusAmazonEc2ContainerServiceDaemonApiOrStr] = UNSET
    """The status of the daemon."""

    current_revisions: Optional[list[DaemonRevisionDetail]] = Field(default=UNSET, alias="currentRevisions")
    """The current daemon revision details, including the running task counts per capacity provider."""

    deployment_arn: Optional[str] = Field(default=UNSET, alias="deploymentArn")
    """The Amazon Resource Name (ARN) of the most recent daemon deployment."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The Unix timestamp for the time when the daemon was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The Unix timestamp for the time when the daemon was last updated."""


class DaemonDetailDict(TypedDict):
    daemon_arn: NotRequired[str]
    cluster_arn: NotRequired[str]
    status: NotRequired[StatusAmazonEc2ContainerServiceDaemonApiOrStr]
    current_revisions: NotRequired[list[DaemonRevisionDetailDict]]
    deployment_arn: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
