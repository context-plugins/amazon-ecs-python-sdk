from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTaskDefinitionFamiliesResponse(SdkBaseModel):
    families: Optional[list[str]] = UNSET
    """The list of task definition family names that match the ListTaskDefinitionFamilies request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListTaskDefinitionFamilies request. When the results of a
    ListTaskDefinitionFamilies request exceed maxResults, this value can be used to retrieve the next page of results.
    This value is null when there are no more results to return."""


class ListTaskDefinitionFamiliesResponseDict(TypedDict):
    families: NotRequired[list[str]]
    next_token: NotRequired[str]
