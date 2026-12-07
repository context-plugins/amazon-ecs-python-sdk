from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_update_gateway_response import StatusUpdateGatewayResponseOrStr


class UpdateGatewayResponse(SdkBaseModel):
    gateway_arn: Optional[str] = Field(default=UNSET, alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway."""

    name: Optional[str] = UNSET
    """The name of the gateway."""

    status: Optional[StatusUpdateGatewayResponseOrStr] = UNSET
    """The status of the gateway. After a successful update request, the status is UPDATE_IN_PROGRESS."""


class UpdateGatewayResponseDict(TypedDict):
    gateway_arn: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusUpdateGatewayResponseOrStr]
