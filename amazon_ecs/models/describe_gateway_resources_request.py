from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeGatewayResourcesRequest(SdkBaseModel):
    gateway: str
    """The name or Amazon Resource Name (ARN) of the gateway."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results that the operation returns in a single page. The maximum value is 20 and the
    default is 10."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a previous paginated request."""


class DescribeGatewayResourcesRequestDict(TypedDict):
    gateway: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
