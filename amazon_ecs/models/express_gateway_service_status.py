from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_code import StatusCodeOrStr


class ExpressGatewayServiceStatus(SdkBaseModel):
    status_code: Optional[StatusCodeOrStr] = Field(default=UNSET, alias="statusCode")
    """The status of the Express service."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """Information about why the Express service is in the current status."""


class ExpressGatewayServiceStatusDict(TypedDict):
    status_code: NotRequired[StatusCodeOrStr]
    status_reason: NotRequired[str]
