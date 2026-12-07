from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAttributesRequest(SdkBaseModel):
    cluster: Optional[str] = UNSET
    """The short name or full Amazon Resource Name (ARN) of the cluster to list attributes. If you do not specify a
    cluster, the default cluster is assumed."""

    target_type: Literal["container-instance"] = Field(default="container-instance", alias="targetType")
    """The type of the target to list attributes with."""

    attribute_name: Optional[str] = Field(default=UNSET, alias="attributeName")
    """The name of the attribute to filter the results with."""

    attribute_value: Optional[str] = Field(default=UNSET, alias="attributeValue")
    """The value of the attribute to filter results with. You must also specify an attribute name to use this
    parameter."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value returned from a ListAttributes request indicating that more results are available to fulfill
    the request and further calls are needed. If maxResults was provided, it's possible the number of results to be
    fewer than maxResults. This token should be treated as an opaque identifier that is only used to retrieve the next
    items in a list and not for other programmatic purposes."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of cluster results that ListAttributes returned in paginated output. When this parameter is
    used, ListAttributes only returns maxResults results in a single page along with a nextToken response element. The
    remaining results of the initial request can be seen by sending another ListAttributes request with the returned
    nextToken value. This value can be between 1 and 100. If this parameter isn't used, then ListAttributes returns up
    to 100 results and a nextToken value if applicable."""


class ListAttributesRequestDict(TypedDict):
    cluster: NotRequired[str]
    target_type: Literal["container-instance"]
    attribute_name: NotRequired[str]
    attribute_value: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
