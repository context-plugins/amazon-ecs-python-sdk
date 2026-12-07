from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_list_gateway_routes_request import StatusListGatewayRoutesRequestOrStr


class ListGatewayRoutesRequest(SdkBaseModel):
    gateway: Optional[str] = UNSET
    """The name or Amazon Resource Name (ARN) of a gateway to filter the results by."""

    cluster: Optional[str] = UNSET
    """The name or Amazon Resource Name (ARN) of a cluster to filter the results by."""

    service: Optional[str] = UNSET
    """The name or Amazon Resource Name (ARN) of a service to filter the results by. Because services can span clusters,
    a service name isn't necessarily unique and can match multiple services."""

    service_container_port_name: Optional[str] = Field(default=UNSET, alias="serviceContainerPortName")
    """The name of a task definition container port to filter the results by."""

    status: Optional[list[StatusListGatewayRoutesRequestOrStr]] = UNSET
    """The gateway route status to filter the results by."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results that the operation returns in a single page. The default is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a previous paginated request."""


class ListGatewayRoutesRequestDict(TypedDict):
    gateway: NotRequired[str]
    cluster: NotRequired[str]
    service: NotRequired[str]
    service_container_port_name: NotRequired[str]
    status: NotRequired[list[StatusListGatewayRoutesRequestOrStr]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
