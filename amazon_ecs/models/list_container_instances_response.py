from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListContainerInstancesResponse(SdkBaseModel):
    container_instance_arns: Optional[list[str]] = Field(default=UNSET, alias="containerInstanceArns")
    """The list of container instances with full ARN entries for each container instance associated with the specified
    cluster."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListContainerInstances request. When the results of a
    ListContainerInstances request exceed maxResults, this value can be used to retrieve the next page of results. This
    value is null when there are no more results to return."""


class ListContainerInstancesResponseDict(TypedDict):
    container_instance_arns: NotRequired[list[str]]
    next_token: NotRequired[str]
