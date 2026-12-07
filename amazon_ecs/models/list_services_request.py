from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.launch_type_list_services_request import LaunchTypeListServicesRequestOrStr
from .enums.resource_management_type_list_services_request import ResourceManagementTypeListServicesRequestOrStr
from .enums.scheduling_strategy_list_services_request import SchedulingStrategyListServicesRequestOrStr


class ListServicesRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster to use when filtering the ListServices results.
    If you do not specify a cluster, the default cluster is assumed."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a ListServices request indicating that more results are available to fulfill
    the request and further calls will be needed. If maxResults was provided, it is possible the number of results to be
    fewer than maxResults. This token should be treated as an opaque identifier that is only used to retrieve the next
    items in a list and not for other programmatic purposes."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of service results that ListServices returned in paginated output. When this parameter is
    used, ListServices only returns maxResults results in a single page along with a nextToken response element. The
    remaining results of the initial request can be seen by sending another ListServices request with the returned
    nextToken value. This value can be between 1 and 100. If this parameter isn't used, then ListServices returns up to
    10 results and a nextToken value if applicable."""

    launch_type: Optional[LaunchTypeListServicesRequestOrStr] = Field(default=UNSET, alias="launchType")
    """The launch type to use when filtering the ListServices results."""

    scheduling_strategy: Optional[SchedulingStrategyListServicesRequestOrStr] = Field(
        default=UNSET, alias="schedulingStrategy"
    )
    """The scheduling strategy to use when filtering the ListServices results."""

    resource_management_type: Optional[ResourceManagementTypeListServicesRequestOrStr] = Field(
        default=UNSET, alias="resourceManagementType"
    )
    """The resourceManagementType type to use when filtering the ListServices results."""


class ListServicesRequestDict(TypedDict):
    cluster: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    launch_type: NotRequired[LaunchTypeListServicesRequestOrStr]
    scheduling_strategy: NotRequired[SchedulingStrategyListServicesRequestOrStr]
    resource_management_type: NotRequired[ResourceManagementTypeListServicesRequestOrStr]
