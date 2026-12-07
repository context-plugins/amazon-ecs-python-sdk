from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeGatewayRouteRequest(SdkBaseModel):
    gateway_route_arn: str = Field(alias="gatewayRouteArn")
    """The Amazon Resource Name (ARN) of the gateway route to describe."""


class DescribeGatewayRouteRequestDict(TypedDict):
    gateway_route_arn: str
