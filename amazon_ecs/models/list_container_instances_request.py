from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_list_container_instances_request import StatusListContainerInstancesRequestOrStr


class ListContainerInstancesRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster that hosts the container instances to list. If
    you do not specify a cluster, the default cluster is assumed."""

    filter: Optional[str] = UNSET
    """You can filter the results of a ListContainerInstances operation with cluster query language statements. For more
    information, see Cluster Query Language in the Amazon Elastic Container Service Developer Guide."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a ListContainerInstances request indicating that more results are available to
    fulfill the request and further calls are needed. If maxResults was provided, it's possible the number of results to
    be fewer than maxResults. This token should be treated as an opaque identifier that is only used to retrieve the
    next items in a list and not for other programmatic purposes."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of container instance results that ListContainerInstances returned in paginated output. When
    this parameter is used, ListContainerInstances only returns maxResults results in a single page along with a
    nextToken response element. The remaining results of the initial request can be seen by sending another
    ListContainerInstances request with the returned nextToken value. This value can be between 1 and 100. If this
    parameter isn't used, then ListContainerInstances returns up to 100 results and a nextToken value if applicable."""

    status: Optional[StatusListContainerInstancesRequestOrStr] = UNSET
    """Filters the container instances by status. For example, if you specify the DRAINING status, the results include
    only container instances that have been set to DRAINING using UpdateContainerInstancesState. If you don't specify
    this parameter, the The default is to include container instances set to all states other than INACTIVE."""


class ListContainerInstancesRequestDict(TypedDict):
    cluster: NotRequired[str]
    filter: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    status: NotRequired[StatusListContainerInstancesRequestOrStr]
