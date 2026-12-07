from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListDaemonsRequest(SdkBaseModel):
    cluster_arn: Optional[str] = Field(default=UNSET, alias="clusterArn")
    """The Amazon Resource Name (ARN) of the cluster to filter daemons by. If you do not specify a cluster, the default
    cluster is assumed."""

    capacity_provider_arns: Optional[list[str]] = Field(default=UNSET, alias="capacityProviderArns")
    """The Amazon Resource Names (ARNs) of the capacity providers to filter daemons by. Only daemons associated with the
    specified capacity providers are returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of daemon results that ListDaemons returned in paginated output. When this parameter is used,
    ListDaemons only returns maxResults results in a single page along with a nextToken response element. The remaining
    results of the initial request can be seen by sending another ListDaemons request with the returned nextToken value.
    This value can be between 1 and 100. If this parameter isn't used, then ListDaemons returns up to 100 results and a
    nextToken value if applicable."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a ListDaemons request indicating that more results are available to fulfill the
    request and further calls will be needed. If maxResults was provided, it's possible for the number of results to be
    fewer than maxResults. This token should be treated as an opaque identifier that is only used to retrieve the next
    items in a list and not for other programmatic purposes."""


class ListDaemonsRequestDict(TypedDict):
    cluster_arn: NotRequired[str]
    capacity_provider_arns: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
