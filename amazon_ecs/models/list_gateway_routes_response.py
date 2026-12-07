from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_route_summary import GatewayRouteSummary, GatewayRouteSummaryDict


class ListGatewayRoutesResponse(SdkBaseModel):
    gateway_routes: Optional[list[GatewayRouteSummary]] = Field(default=UNSET, alias="gatewayRoutes")
    """The gateway routes that match the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future request to retrieve the next page of results. This value is null when
    there are no more results to return."""


class ListGatewayRoutesResponseDict(TypedDict):
    gateway_routes: NotRequired[list[GatewayRouteSummaryDict]]
    next_token: NotRequired[str]
