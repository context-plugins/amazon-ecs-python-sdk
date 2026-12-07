from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_ec2_container_service_gateway_api import StatusAmazonEc2ContainerServiceGatewayApiOrStr


class AssociateGatewayWithClusterResponse(SdkBaseModel):
    gateway_arn: Optional[str] = Field(default=UNSET, alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The Amazon Resource Name (ARN) of the cluster."""

    status: Optional[StatusAmazonEc2ContainerServiceGatewayApiOrStr] = UNSET
    """The status of the association. A new association is ACTIVE."""


class AssociateGatewayWithClusterResponseDict(TypedDict):
    gateway_arn: NotRequired[str]
    cluster_arn: NotRequired[str]
    status: NotRequired[StatusAmazonEc2ContainerServiceGatewayApiOrStr]
