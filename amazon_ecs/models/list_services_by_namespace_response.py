from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListServicesByNamespaceResponse(SdkBaseModel):
    service_arns: Optional[list[str]] = Field(default=UNSET, alias="serviceArns")
    """The list of full ARN entries for each service that's associated with the specified namespace."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListServicesByNamespace request. When the results of a
    ListServicesByNamespace request exceed maxResults, this value can be used to retrieve the next page of results. When
    there are no more results to return, this value is null."""


class ListServicesByNamespaceResponseDict(TypedDict):
    service_arns: NotRequired[list[str]]
    next_token: NotRequired[str]
