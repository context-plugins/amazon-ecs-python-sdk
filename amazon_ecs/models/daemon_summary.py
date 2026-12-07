from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_ec2_container_service_daemon_api import StatusAmazonEc2ContainerServiceDaemonApiOrStr


class DaemonSummary(SdkBaseModel):
    daemon_arn: Optional[str] = Field(default=UNSET, alias="daemonArn")
    """The Amazon Resource Name (ARN) of the daemon."""

    status: Optional[StatusAmazonEc2ContainerServiceDaemonApiOrStr] = UNSET
    """The status of the daemon."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The Unix timestamp for the time when the daemon was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The Unix timestamp for the time when the daemon was last updated."""


class DaemonSummaryDict(TypedDict):
    daemon_arn: NotRequired[str]
    status: NotRequired[StatusAmazonEc2ContainerServiceDaemonApiOrStr]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
