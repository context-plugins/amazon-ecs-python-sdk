from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute import Attribute, AttributeDict


class ListAttributesResponse(SdkBaseModel):
    attributes: Optional[list[Attribute]] = UNSET
    """A list of attribute objects that meet the criteria of the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListAttributes request. When the results of a ListAttributes request
    exceed maxResults, this value can be used to retrieve the next page of results. This value is null when there are no
    more results to return."""


class ListAttributesResponseDict(TypedDict):
    attributes: NotRequired[list[AttributeDict]]
    next_token: NotRequired[str]
