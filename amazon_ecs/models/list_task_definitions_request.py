from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.sort_amazon_ec2_container_service_task_definitions_api import (
    SortAmazonEc2ContainerServiceTaskDefinitionsApiOrStr,
)
from .enums.status_list_task_definitions_request import StatusListTaskDefinitionsRequestOrStr


class ListTaskDefinitionsRequest(SdkBaseModel):
    family_prefix: Optional[str] = Field(default=UNSET, alias="familyPrefix")
    """The full family name to filter the ListTaskDefinitions results with. Specifying a familyPrefix limits the listed
    task definitions to task definition revisions that belong to that family."""

    status: Optional[StatusListTaskDefinitionsRequestOrStr] = UNSET
    """The task definition status to filter the ListTaskDefinitions results with. By default, only ACTIVE task
    definitions are listed. By setting this parameter to INACTIVE, you can view task definitions that are INACTIVE as
    long as an active task or service still references them. If you paginate the resulting output, be sure to keep the
    status value constant in each subsequent request."""

    sort: Optional[SortAmazonEc2ContainerServiceTaskDefinitionsApiOrStr] = UNSET
    """The order to sort the results in. Valid values are ASC and DESC. By default, (ASC) task definitions are listed
    lexicographically by family name and in ascending numerical order by revision so that the newest task definitions in
    a family are listed last. Setting this parameter to DESC reverses the sort order on family name and revision. This
    is so that the newest task definitions in a family are listed first."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a ListTaskDefinitions request indicating that more results are available to
    fulfill the request and further calls will be needed. If maxResults was provided, it is possible the number of
    results to be fewer than maxResults. This token should be treated as an opaque identifier that is only used to
    retrieve the next items in a list and not for other programmatic purposes."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of task definition results that ListTaskDefinitions returned in paginated output. When this
    parameter is used, ListTaskDefinitions only returns maxResults results in a single page along with a nextToken
    response element. The remaining results of the initial request can be seen by sending another ListTaskDefinitions
    request with the returned nextToken value. This value can be between 1 and 100. If this parameter isn't used, then
    ListTaskDefinitions returns up to 100 results and a nextToken value if applicable."""


class ListTaskDefinitionsRequestDict(TypedDict):
    family_prefix: NotRequired[str]
    status: NotRequired[StatusListTaskDefinitionsRequestOrStr]
    sort: NotRequired[SortAmazonEc2ContainerServiceTaskDefinitionsApiOrStr]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
