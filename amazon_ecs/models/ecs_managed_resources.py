from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_connection import GatewayConnection, GatewayConnectionDict
from .managed_auto_scaling import ManagedAutoScaling, ManagedAutoScalingDict
from .managed_ingress_path import ManagedIngressPath, ManagedIngressPathDict
from .managed_log_group import ManagedLogGroup, ManagedLogGroupDict
from .managed_metric_alarm import ManagedMetricAlarm, ManagedMetricAlarmDict
from .managed_security_group import ManagedSecurityGroup, ManagedSecurityGroupDict


class EcsManagedResources(SdkBaseModel):
    ingress_paths: Optional[list[ManagedIngressPath]] = Field(default=UNSET, alias="ingressPaths")
    """The ingress paths and endpoints for the Express service."""

    auto_scaling: Optional[ManagedAutoScaling] = Field(default=UNSET, alias="autoScaling")
    metric_alarms: Optional[list[ManagedMetricAlarm]] = Field(default=UNSET, alias="metricAlarms")
    """The CloudWatch metric alarms associated with the Express service."""

    service_security_groups: Optional[list[ManagedSecurityGroup]] = Field(default=UNSET, alias="serviceSecurityGroups")
    """The security groups managed by the Express service."""

    log_groups: Optional[list[ManagedLogGroup]] = Field(default=UNSET, alias="logGroups")
    """The log groups managed by the Express service."""

    gateway_connections: Optional[list[GatewayConnection]] = Field(default=UNSET, alias="gatewayConnections")
    """The gateway-managed connections for the service revision, including the gateway routes and infrastructure that a
    gateway created for the service's connector."""


class EcsManagedResourcesDict(TypedDict):
    ingress_paths: NotRequired[list[ManagedIngressPathDict]]
    auto_scaling: NotRequired[ManagedAutoScalingDict]
    metric_alarms: NotRequired[list[ManagedMetricAlarmDict]]
    service_security_groups: NotRequired[list[ManagedSecurityGroupDict]]
    log_groups: NotRequired[list[ManagedLogGroupDict]]
    gateway_connections: NotRequired[list[GatewayConnectionDict]]
