from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_gateway_cluster_association_summary import StatusGatewayClusterAssociationSummaryOrStr


class GatewayClusterAssociationSummary(SdkBaseModel):
    gateway_arn: Optional[str] = Field(default=UNSET, alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway."""

    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The Amazon Resource Name (ARN) of the cluster."""

    status: Optional[StatusGatewayClusterAssociationSummaryOrStr] = UNSET
    """The status of the association."""


class GatewayClusterAssociationSummaryDict(TypedDict):
    gateway_arn: NotRequired[str]
    cluster_arn: NotRequired[str]
    status: NotRequired[StatusGatewayClusterAssociationSummaryOrStr]
