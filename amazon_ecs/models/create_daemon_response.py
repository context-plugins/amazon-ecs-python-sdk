from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_ec2_container_service_daemon_api import StatusAmazonEc2ContainerServiceDaemonApiOrStr


class CreateDaemonResponse(SdkBaseModel):
    daemon_arn: Optional[str] = Field(default=UNSET, alias="daemonArn")
    """The Amazon Resource Name (ARN) of the daemon."""

    status: Optional[StatusAmazonEc2ContainerServiceDaemonApiOrStr] = UNSET
    """The status of the daemon."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The Unix timestamp for the time when the daemon was created."""

    deployment_arn: Optional[str] = Field(default=UNSET, alias="deploymentArn")
    """The Amazon Resource Name (ARN) of the initial daemon deployment. This deployment places daemon tasks on each
    container instance of the specified capacity providers."""


class CreateDaemonResponseDict(TypedDict):
    daemon_arn: NotRequired[str]
    status: NotRequired[StatusAmazonEc2ContainerServiceDaemonApiOrStr]
    created_at: NotRequired[RFC3339DateTime]
    deployment_arn: NotRequired[str]
