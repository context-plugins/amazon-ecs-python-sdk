from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_delete_gateway_response import StatusDeleteGatewayResponseOrStr


class DeleteGatewayResponse(SdkBaseModel):
    gateway_arn: Optional[str] = Field(default=UNSET, alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the deleted gateway."""

    name: Optional[str] = UNSET
    """The name of the deleted gateway."""

    status: Optional[StatusDeleteGatewayResponseOrStr] = UNSET
    """The status of the gateway. After a successful delete, the status is DELETED."""


class DeleteGatewayResponseDict(TypedDict):
    gateway_arn: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusDeleteGatewayResponseOrStr]
