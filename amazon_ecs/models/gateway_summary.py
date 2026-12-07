from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_updateinprogress import StatusUpdateinprogressOrStr


class GatewaySummary(SdkBaseModel):
    gateway_arn: Optional[str] = Field(default=UNSET, alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway."""

    name: Optional[str] = UNSET
    """The name of the gateway."""

    status: Optional[StatusUpdateinprogressOrStr] = UNSET
    """The status of the gateway."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The Unix timestamp for the time when the gateway was created."""


class GatewaySummaryDict(TypedDict):
    gateway_arn: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusUpdateinprogressOrStr]
    created_at: NotRequired[RFC3339DateTime]
