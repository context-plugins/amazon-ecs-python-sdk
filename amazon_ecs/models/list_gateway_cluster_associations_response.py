from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_cluster_association_summary import GatewayClusterAssociationSummary, GatewayClusterAssociationSummaryDict


class ListGatewayClusterAssociationsResponse(SdkBaseModel):
    gateway_cluster_associations: Optional[list[GatewayClusterAssociationSummary]] = Field(
        default=UNSET, alias="gatewayClusterAssociations"
    )
    """The gateway-cluster associations that match the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future request to retrieve the next page of results. This value is null when
    there are no more results to return."""


class ListGatewayClusterAssociationsResponseDict(TypedDict):
    gateway_cluster_associations: NotRequired[list[GatewayClusterAssociationSummaryDict]]
    next_token: NotRequired[str]
