from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeGatewayRequest(SdkBaseModel):
    gateway: str
    """The name or Amazon Resource Name (ARN) of the gateway to describe."""


class DescribeGatewayRequestDict(TypedDict):
    gateway: str
