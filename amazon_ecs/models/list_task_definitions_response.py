from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTaskDefinitionsResponse(SdkBaseModel):
    task_definition_arns: Optional[list[str]] = Field(default=UNSET, alias="taskDefinitionArns")
    """The list of task definition Amazon Resource Name (ARN) entries for the ListTaskDefinitions request."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListTaskDefinitions request. When the results of a ListTaskDefinitions
    request exceed maxResults, this value can be used to retrieve the next page of results. This value is null when
    there are no more results to return."""


class ListTaskDefinitionsResponseDict(TypedDict):
    task_definition_arns: NotRequired[list[str]]
    next_token: NotRequired[str]
