from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_list_task_definition_families_request import StatusListTaskDefinitionFamiliesRequestOrStr


class ListTaskDefinitionFamiliesRequest(SdkBaseModel):
    family_prefix: Optional[str] = Field(default=UNSET, alias="familyPrefix")
    """The familyPrefix is a string that's used to filter the results of ListTaskDefinitionFamilies. If you specify a
    familyPrefix, only task definition family names that begin with the familyPrefix string are returned."""

    status: Optional[StatusListTaskDefinitionFamiliesRequestOrStr] = UNSET
    """The task definition family status to filter the ListTaskDefinitionFamilies results with. By default, both ACTIVE
    and INACTIVE task definition families are listed. If this parameter is set to ACTIVE, only task definition families
    that have an ACTIVE task definition revision are returned. If this parameter is set to INACTIVE, only task
    definition families that do not have any ACTIVE task definition revisions are returned. If you paginate the
    resulting output, be sure to keep the status value constant in each subsequent request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a ListTaskDefinitionFamilies request indicating that more results are available
    to fulfill the request and further calls will be needed. If maxResults was provided, it is possible the number of
    results to be fewer than maxResults. This token should be treated as an opaque identifier that is only used to
    retrieve the next items in a list and not for other programmatic purposes."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of task definition family results that ListTaskDefinitionFamilies returned in paginated
    output. When this parameter is used, ListTaskDefinitions only returns maxResults results in a single page along with
    a nextToken response element. The remaining results of the initial request can be seen by sending another
    ListTaskDefinitionFamilies request with the returned nextToken value. This value can be between 1 and 100. If this
    parameter isn't used, then ListTaskDefinitionFamilies returns up to 100 results and a nextToken value if
    applicable."""


class ListTaskDefinitionFamiliesRequestDict(TypedDict):
    family_prefix: NotRequired[str]
    status: NotRequired[StatusListTaskDefinitionFamiliesRequestOrStr]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
