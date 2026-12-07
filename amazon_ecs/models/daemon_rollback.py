from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DaemonRollback(SdkBaseModel):
    reason: Optional[str] = UNSET
    """The reason the rollback happened. For example, the circuit breaker initiated the rollback operation."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The time that the rollback started. The format is yyyy-MM-dd HH:mm:ss.SSSSSS."""

    rollback_target_daemon_revision_arn: Optional[str] = Field(default=UNSET, alias="rollbackTargetDaemonRevisionArn")
    """The ARN of the daemon revision deployed as part of the rollback."""

    rollback_capacity_providers: Optional[list[str]] = Field(default=UNSET, alias="rollbackCapacityProviders")
    """The capacity providers involved in the rollback."""


class DaemonRollbackDict(TypedDict):
    reason: NotRequired[str]
    started_at: NotRequired[RFC3339DateTime]
    rollback_target_daemon_revision_arn: NotRequired[str]
    rollback_capacity_providers: NotRequired[list[str]]
