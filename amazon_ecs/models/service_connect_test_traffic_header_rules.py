from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_connect_test_traffic_header_match_rules import (
    ServiceConnectTestTrafficHeaderMatchRules,
    ServiceConnectTestTrafficHeaderMatchRulesDict,
)


class ServiceConnectTestTrafficHeaderRules(SdkBaseModel):
    name: str
    """The name of the HTTP header to examine for test traffic routing. Common examples include custom headers like
    X-Test-Version or X-Canary-Request that can be used to identify test traffic."""

    value: Optional[ServiceConnectTestTrafficHeaderMatchRules] = UNSET


class ServiceConnectTestTrafficHeaderRulesDict(TypedDict):
    name: str
    value: NotRequired[ServiceConnectTestTrafficHeaderMatchRulesDict]
