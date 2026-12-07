from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_test_traffic_header import GatewayTestTrafficHeader, GatewayTestTrafficHeaderDict


class GatewayAlbTestTrafficRules(SdkBaseModel):
    header: Optional[GatewayTestTrafficHeader] = UNSET


class GatewayAlbTestTrafficRulesDict(TypedDict):
    header: NotRequired[GatewayTestTrafficHeaderDict]
