from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_summary import GatewaySummary, GatewaySummaryDict


class ListGatewaysResponse(SdkBaseModel):
    gateways: Optional[list[GatewaySummary]] = UNSET
    """The list of gateways that match the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListGateways request. When the results of a ListGateways request
    exceed maxResults, this value can be used to retrieve the next page of results. This value is null when there are no
    more results to return."""


class ListGatewaysResponseDict(TypedDict):
    gateways: NotRequired[list[GatewaySummaryDict]]
    next_token: NotRequired[str]
