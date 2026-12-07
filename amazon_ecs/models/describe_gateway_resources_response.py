from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_resources import GatewayResources, GatewayResourcesDict


class DescribeGatewayResourcesResponse(SdkBaseModel):
    gateway_resources: Optional[GatewayResources] = Field(default=UNSET, alias="gatewayResources")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future request to retrieve the next page of results. This value is null when
    there are no more results to return."""


class DescribeGatewayResourcesResponseDict(TypedDict):
    gateway_resources: NotRequired[GatewayResourcesDict]
    next_token: NotRequired[str]
