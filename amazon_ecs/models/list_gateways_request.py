from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_list_gateways_request import StatusListGatewaysRequestOrStr


class ListGatewaysRequest(SdkBaseModel):
    names: Optional[list[str]] = UNSET
    """The gateway names to filter the results by. You can specify up to 10 names."""

    status: Optional[list[StatusListGatewaysRequestOrStr]] = UNSET
    """The gateway statuses to filter the results by."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of gateway results that ListGateways returns in a single page. The default is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a previous paginated ListGateways request where maxResults was used and the
    results exceeded the value of that parameter. Pagination continues from the end of the previous results."""


class ListGatewaysRequestDict(TypedDict):
    names: NotRequired[list[str]]
    status: NotRequired[list[StatusListGatewaysRequestOrStr]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
