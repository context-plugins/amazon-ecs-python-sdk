from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .created_at import CreatedAt, CreatedAtDict
from .enums.status_list_service_deployments_request import StatusListServiceDeploymentsRequestOrStr


class ListServiceDeploymentsRequest(SdkBaseModel):
    service: str
    """The ARN or name of the service"""

    cluster: Optional[str] = UNSET
    """The cluster that hosts the service. This can either be the cluster name or ARN. Starting April 15, 2023, Amazon
    Web Services will not onboard new customers to Amazon Elastic Inference (EI), and will help current customers
    migrate their workloads to options that offer better price and performance. If you don't specify a cluster, default
    is used."""

    status: Optional[list[StatusListServiceDeploymentsRequestOrStr]] = UNSET
    """An optional filter you can use to narrow the results. If you do not specify a status, then all status values are
    included in the result."""

    created_at: Optional[CreatedAt] = Field(default=UNSET, alias="createdAt")
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a ListServiceDeployments request indicating that more results are available to
    fulfill the request and further calls are needed. If you provided maxResults, it's possible the number of results is
    fewer than maxResults."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of service deployment results that ListServiceDeployments returned in paginated output. When
    this parameter is used, ListServiceDeployments only returns maxResults results in a single page along with a
    nextToken response element. The remaining results of the initial request can be seen by sending another
    ListServiceDeployments request with the returned nextToken value. This value can be between 1 and 100. If this
    parameter isn't used, then ListServiceDeployments returns up to 20 results and a nextToken value if applicable."""


class ListServiceDeploymentsRequestDict(TypedDict):
    service: str
    cluster: NotRequired[str]
    status: NotRequired[list[StatusListServiceDeploymentsRequestOrStr]]
    created_at: NotRequired[CreatedAtDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
