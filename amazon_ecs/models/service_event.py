from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ServiceEvent(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID string for the event."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The Unix timestamp for the time when the event was triggered."""

    message: Optional[str] = UNSET
    """The event message."""


class ServiceEventDict(TypedDict):
    id: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    message: NotRequired[str]
