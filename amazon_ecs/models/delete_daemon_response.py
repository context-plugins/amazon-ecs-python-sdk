from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_delete_daemon_response import StatusDeleteDaemonResponseOrStr


class DeleteDaemonResponse(SdkBaseModel):
    daemon_arn: Optional[str] = Field(default=UNSET, alias="daemonArn")
    """The Amazon Resource Name (ARN) of the daemon."""

    status: Optional[StatusDeleteDaemonResponseOrStr] = UNSET
    """The status of the daemon. After you call DeleteDaemon, the status changes to DELETE_IN_PROGRESS."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The Unix timestamp for the time when the daemon was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The Unix timestamp for the time when the daemon was last updated."""

    deployment_arn: Optional[str] = Field(default=UNSET, alias="deploymentArn")
    """The Amazon Resource Name (ARN) of the daemon deployment that was triggered by the delete operation. This
    deployment drains existing daemon tasks from the container instances."""


class DeleteDaemonResponseDict(TypedDict):
    daemon_arn: NotRequired[str]
    status: NotRequired[StatusDeleteDaemonResponseOrStr]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    deployment_arn: NotRequired[str]
