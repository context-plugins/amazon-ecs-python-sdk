from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_elb_access_log_destination import GatewayElbAccessLogDestination, GatewayElbAccessLogDestinationDict


class GatewayElbAccessLogConfiguration(SdkBaseModel):
    destination: Optional[GatewayElbAccessLogDestination] = UNSET
    """Exactly one member is set."""


class GatewayElbAccessLogConfigurationDict(TypedDict):
    destination: NotRequired[GatewayElbAccessLogDestinationDict]
