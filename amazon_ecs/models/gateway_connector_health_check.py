from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.health_check_protocol import HealthCheckProtocolOrStr
from .gateway_connector_health_check_matcher import (
    GatewayConnectorHealthCheckMatcher,
    GatewayConnectorHealthCheckMatcherDict,
)


class GatewayConnectorHealthCheck(SdkBaseModel):
    health_check_protocol: Optional[HealthCheckProtocolOrStr] = Field(default=UNSET, alias="healthCheckProtocol")
    """The protocol that the gateway uses to perform health checks. Valid values: HTTP - Health checks are performed
    over HTTP. HTTPS - Health checks are performed over HTTPS."""

    health_check_port: Optional[int] = Field(default=UNSET, alias="healthCheckPort")
    """The port that the gateway uses to perform health checks on the targets."""

    health_check_path: Optional[str] = Field(default=UNSET, alias="healthCheckPath")
    """The destination path for health check requests."""

    health_check_timeout_seconds: Optional[int] = Field(default=UNSET, alias="healthCheckTimeoutSeconds")
    """The amount of time, in seconds, during which no response from a target means a failed health check."""

    health_check_interval_seconds: Optional[int] = Field(default=UNSET, alias="healthCheckIntervalSeconds")
    """The approximate amount of time, in seconds, between health checks of an individual target."""

    healthy_threshold_count: Optional[int] = Field(default=UNSET, alias="healthyThresholdCount")
    """The number of consecutive successful health checks that a target must pass before the gateway considers it
    healthy."""

    unhealthy_threshold_count: Optional[int] = Field(default=UNSET, alias="unhealthyThresholdCount")
    """The number of consecutive failed health checks that a target must fail before the gateway considers it
    unhealthy."""

    matcher: Optional[GatewayConnectorHealthCheckMatcher] = UNSET


class GatewayConnectorHealthCheckDict(TypedDict):
    health_check_protocol: NotRequired[HealthCheckProtocolOrStr]
    health_check_port: NotRequired[int]
    health_check_path: NotRequired[str]
    health_check_timeout_seconds: NotRequired[int]
    health_check_interval_seconds: NotRequired[int]
    healthy_threshold_count: NotRequired[int]
    unhealthy_threshold_count: NotRequired[int]
    matcher: NotRequired[GatewayConnectorHealthCheckMatcherDict]
