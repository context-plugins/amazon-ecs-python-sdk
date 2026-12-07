from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListClustersResponse(SdkBaseModel):
    cluster_arns: Optional[list[str]] = Field(default=UNSET, alias="clusterArns")
    """The list of full Amazon Resource Name (ARN) entries for each cluster that's associated with your account."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListClusters request. When the results of a ListClusters request
    exceed maxResults, this value can be used to retrieve the next page of results. This value is null when there are no
    more results to return."""


class ListClustersResponseDict(TypedDict):
    cluster_arns: NotRequired[list[str]]
    next_token: NotRequired[str]
