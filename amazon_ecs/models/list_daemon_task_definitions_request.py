from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.revision import RevisionOrStr
from .enums.sort import SortOrStr
from .enums.status_list_daemon_task_definitions_request import StatusListDaemonTaskDefinitionsRequestOrStr


class ListDaemonTaskDefinitionsRequest(SdkBaseModel):
    family_prefix: Optional[str] = Field(default=UNSET, alias="familyPrefix")
    """The full family name to filter the ListDaemonTaskDefinitions results with. Specifying a familyPrefix limits the
    listed daemon task definitions to daemon task definition families that start with the familyPrefix string."""

    family: Optional[str] = UNSET
    """The exact name of the daemon task definition family to filter results with."""

    revision: Optional[RevisionOrStr] = UNSET
    """The revision filter to apply. Specify LAST_REGISTERED to return only the last registered revision for each daemon
    task definition family."""

    status: Optional[StatusListDaemonTaskDefinitionsRequestOrStr] = UNSET
    """The daemon task definition status to filter the ListDaemonTaskDefinitions results with. By default, only ACTIVE
    daemon task definitions are listed. If you set this parameter to DELETE_IN_PROGRESS, only daemon task definitions
    that are in the process of being deleted are listed. If you set this parameter to ALL, all daemon task definitions
    are listed regardless of status."""

    sort: Optional[SortOrStr] = UNSET
    """The order to sort the results. Valid values are ASC and DESC. By default (ASC), daemon task definitions are
    listed in ascending order by family name and revision number."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a ListDaemonTaskDefinitions request indicating that more results are available
    to fulfill the request and further calls will be needed. If maxResults was provided, it's possible for the number of
    results to be fewer than maxResults. This token should be treated as an opaque identifier that is only used to
    retrieve the next items in a list and not for other programmatic purposes."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of daemon task definition results that ListDaemonTaskDefinitions returned in paginated output.
    When this parameter is used, ListDaemonTaskDefinitions only returns maxResults results in a single page along with a
    nextToken response element. The remaining results of the initial request can be seen by sending another
    ListDaemonTaskDefinitions request with the returned nextToken value. This value can be between 1 and 100. If this
    parameter isn't used, then ListDaemonTaskDefinitions returns up to 100 results and a nextToken value if
    applicable."""


class ListDaemonTaskDefinitionsRequestDict(TypedDict):
    family_prefix: NotRequired[str]
    family: NotRequired[str]
    revision: NotRequired[RevisionOrStr]
    status: NotRequired[StatusListDaemonTaskDefinitionsRequestOrStr]
    sort: NotRequired[SortOrStr]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
