from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_create_gateway_response import StatusCreateGatewayResponseOrStr


class CreateGatewayResponse(SdkBaseModel):
    gateway_arn: Optional[str] = Field(default=UNSET, alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway."""

    name: Optional[str] = UNSET
    """The name of the gateway."""

    status: Optional[StatusCreateGatewayResponseOrStr] = UNSET
    """The status of the gateway. A newly created gateway is always ACTIVE."""


class CreateGatewayResponseDict(TypedDict):
    gateway_arn: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusCreateGatewayResponseOrStr]
