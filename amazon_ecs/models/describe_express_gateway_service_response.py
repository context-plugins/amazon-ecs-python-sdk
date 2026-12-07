from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecs_express_gateway_service import EcsExpressGatewayService, EcsExpressGatewayServiceDict


class DescribeExpressGatewayServiceResponse(SdkBaseModel):
    service: Optional[EcsExpressGatewayService] = UNSET


class DescribeExpressGatewayServiceResponseDict(TypedDict):
    service: NotRequired[EcsExpressGatewayServiceDict]
