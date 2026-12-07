from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_route import GatewayRoute, GatewayRouteDict


class DescribeGatewayRouteResponse(SdkBaseModel):
    gateway_route: Optional[GatewayRoute] = Field(default=UNSET, alias="gatewayRoute")


class DescribeGatewayRouteResponseDict(TypedDict):
    gateway_route: NotRequired[GatewayRouteDict]
