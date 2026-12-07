from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .service_connect_test_traffic_header_rules import (
    ServiceConnectTestTrafficHeaderRules,
    ServiceConnectTestTrafficHeaderRulesDict,
)


class ServiceConnectTestTrafficRules(SdkBaseModel):
    header: ServiceConnectTestTrafficHeaderRules


class ServiceConnectTestTrafficRulesDict(TypedDict):
    header: ServiceConnectTestTrafficHeaderRulesDict
