from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_connector_filters import GatewayConnectorFilters, GatewayConnectorFiltersDict
from .gateway_connector_health_check import GatewayConnectorHealthCheck, GatewayConnectorHealthCheckDict


class GatewayConnector(SdkBaseModel):
    port_name: str = Field(alias="portName")
    """The name of the service port that the gateway routes ingress traffic to."""

    health_check: Optional[GatewayConnectorHealthCheck] = Field(default=UNSET, alias="healthCheck")
    filters: Optional[GatewayConnectorFilters] = UNSET


class GatewayConnectorDict(TypedDict):
    port_name: str
    health_check: NotRequired[GatewayConnectorHealthCheckDict]
    filters: NotRequired[GatewayConnectorFiltersDict]
