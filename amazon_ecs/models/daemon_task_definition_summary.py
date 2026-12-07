from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_daemon_task_definition_summary import StatusDaemonTaskDefinitionSummaryOrStr


class DaemonTaskDefinitionSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the daemon task definition."""

    registered_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="registeredAt")
    """The Unix timestamp for the time when the daemon task definition was registered."""

    registered_by: Optional[str] = Field(default=UNSET, alias="registeredBy")
    """The principal that registered the daemon task definition."""

    delete_requested_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="deleteRequestedAt")
    """The Unix timestamp for the time when the daemon task definition delete was requested."""

    status: Optional[StatusDaemonTaskDefinitionSummaryOrStr] = UNSET
    """The status of the daemon task definition."""


class DaemonTaskDefinitionSummaryDict(TypedDict):
    arn: NotRequired[str]
    registered_at: NotRequired[RFC3339DateTime]
    registered_by: NotRequired[str]
    delete_requested_at: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusDaemonTaskDefinitionSummaryOrStr]
