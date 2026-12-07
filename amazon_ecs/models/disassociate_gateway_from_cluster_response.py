from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_disassociate_gateway_from_cluster_response import StatusDisassociateGatewayFromClusterResponseOrStr


class DisassociateGatewayFromClusterResponse(SdkBaseModel):
    gateway_arn: Optional[str] = Field(default=UNSET, alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The Amazon Resource Name (ARN) of the cluster."""

    status: Optional[StatusDisassociateGatewayFromClusterResponseOrStr] = UNSET
    """The status of the association. After a successful request, the status is DISASSOCIATING until all routes are
    removed, after which the association is deleted."""


class DisassociateGatewayFromClusterResponseDict(TypedDict):
    gateway_arn: NotRequired[str]
    cluster_arn: NotRequired[str]
    status: NotRequired[StatusDisassociateGatewayFromClusterResponseOrStr]
