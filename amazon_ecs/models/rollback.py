from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Rollback(SdkBaseModel):
    reason: Optional[str] = UNSET
    """The reason the rollback happened. For example, the circuit breaker initiated the rollback operation."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """Time time that the rollback started. The format is yyyy-MM-dd HH:mm:ss.SSSSSS."""

    service_revision_arn: Optional[str] = Field(default=UNSET, alias="serviceRevisionArn")
    """The ARN of the service revision deployed as part of the rollback."""


class RollbackDict(TypedDict):
    reason: NotRequired[str]
    started_at: NotRequired[RFC3339DateTime]
    service_revision_arn: NotRequired[str]
