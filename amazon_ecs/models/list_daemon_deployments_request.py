from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .created_at import CreatedAt, CreatedAtDict
from .enums.status_list_daemon_deployments_request import StatusListDaemonDeploymentsRequestOrStr


class ListDaemonDeploymentsRequest(SdkBaseModel):
    daemon_arn: str = Field(alias="daemonArn")
    """The Amazon Resource Name (ARN) of the daemon to list deployments for."""

    status: Optional[list[StatusListDaemonDeploymentsRequestOrStr]] = UNSET
    """An optional filter to narrow the ListDaemonDeployments results by deployment status. If you don't specify a
    status, all deployments are returned."""

    created_at: Optional[CreatedAt] = Field(default=UNSET, alias="createdAt")
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of daemon deployment results that ListDaemonDeployments returned in paginated output. When
    this parameter is used, ListDaemonDeployments only returns maxResults results in a single page along with a
    nextToken response element. The remaining results of the initial request can be seen by sending another
    ListDaemonDeployments request with the returned nextToken value. This value can be between 1 and 100. If this
    parameter isn't used, then ListDaemonDeployments returns up to 20 results and a nextToken value if applicable."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a ListDaemonDeployments request indicating that more results are available to
    fulfill the request and further calls will be needed. If maxResults was provided, it's possible for the number of
    results to be fewer than maxResults. This token should be treated as an opaque identifier that is only used to
    retrieve the next items in a list and not for other programmatic purposes."""


class ListDaemonDeploymentsRequestDict(TypedDict):
    daemon_arn: str
    status: NotRequired[list[StatusListDaemonDeploymentsRequestOrStr]]
    created_at: NotRequired[CreatedAtDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
