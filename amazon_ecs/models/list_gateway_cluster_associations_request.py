from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_list_gateway_cluster_associations_request import StatusListGatewayClusterAssociationsRequestOrStr


class ListGatewayClusterAssociationsRequest(SdkBaseModel):
    gateway: Optional[str] = UNSET
    """The name or Amazon Resource Name (ARN) of a gateway to filter the results by."""

    cluster: Optional[str] = UNSET
    """The name or Amazon Resource Name (ARN) of a cluster to filter the results by."""

    status: Optional[list[StatusListGatewayClusterAssociationsRequestOrStr]] = UNSET
    """The association status to filter the results by."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results that the operation returns in a single page. The default is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a previous paginated request."""


class ListGatewayClusterAssociationsRequestDict(TypedDict):
    gateway: NotRequired[str]
    cluster: NotRequired[str]
    status: NotRequired[list[StatusListGatewayClusterAssociationsRequestOrStr]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
