from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.access_type_gateway_connector_filters import AccessTypeGatewayConnectorFiltersOrStr


class GatewayConnectorFiltersAmazonEc2ContainerServiceOperationsApi(SdkBaseModel):
    access_types: Optional[list[AccessTypeGatewayConnectorFiltersOrStr]] = Field(default=UNSET, alias="accessTypes")
    """The access types of the gateway ingress paths that the connector applies to. The access type can be one of the
    following values: PUBLIC - The ingress path is publicly accessible. PRIVATE - The ingress path is only accessible
    privately."""


class GatewayConnectorFiltersAmazonEc2ContainerServiceOperationsApiDict(TypedDict):
    access_types: NotRequired[list[AccessTypeGatewayConnectorFiltersOrStr]]
