from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.access_type_amazon_ec2_container_service_express_gateway_service_api import (
    AccessTypeAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr,
)


class IngressPathSummary(SdkBaseModel):
    access_type: AccessTypeAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr = Field(alias="accessType")
    """The type of access to the endpoint for the Express service."""

    endpoint: str
    """The endpoint for access to the service."""


class IngressPathSummaryDict(TypedDict):
    access_type: AccessTypeAmazonEc2ContainerServiceExpressGatewayServiceApiOrStr
    endpoint: str
