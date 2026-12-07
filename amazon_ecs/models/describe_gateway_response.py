from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway import Gateway, GatewayDict


class DescribeGatewayResponse(SdkBaseModel):
    gateway: Optional[Gateway] = UNSET


class DescribeGatewayResponseDict(TypedDict):
    gateway: NotRequired[GatewayDict]
