from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_elb_access_log_s3_destination import (
    GatewayElbAccessLogS3Destination,
    GatewayElbAccessLogS3DestinationDict,
)


class GatewayElbAccessLogDestination(SdkBaseModel):
    """Exactly one member is set."""

    s3: Optional[GatewayElbAccessLogS3Destination] = UNSET


class GatewayElbAccessLogDestinationDict(TypedDict):
    s3: NotRequired[GatewayElbAccessLogS3DestinationDict]
