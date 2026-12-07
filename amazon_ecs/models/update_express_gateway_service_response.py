from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .updated_express_gateway_service import UpdatedExpressGatewayService, UpdatedExpressGatewayServiceDict


class UpdateExpressGatewayServiceResponse(SdkBaseModel):
    service: Optional[UpdatedExpressGatewayService] = UNSET


class UpdateExpressGatewayServiceResponseDict(TypedDict):
    service: NotRequired[UpdatedExpressGatewayServiceDict]
