from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListServicesResponse(SdkBaseModel):
    service_arns: Optional[list[str]] = Field(default=UNSET, alias="serviceArns")
    """The list of full ARN entries for each service that's associated with the specified cluster."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListServices request. When the results of a ListServices request
    exceed maxResults, this value can be used to retrieve the next page of results. This value is null when there are no
    more results to return."""


class ListServicesResponseDict(TypedDict):
    service_arns: NotRequired[list[str]]
    next_token: NotRequired[str]
