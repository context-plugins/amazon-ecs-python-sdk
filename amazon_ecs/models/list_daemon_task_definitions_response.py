from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daemon_task_definition_summary import DaemonTaskDefinitionSummary, DaemonTaskDefinitionSummaryDict


class ListDaemonTaskDefinitionsResponse(SdkBaseModel):
    daemon_task_definitions: Optional[list[DaemonTaskDefinitionSummary]] = Field(
        default=UNSET, alias="daemonTaskDefinitions"
    )
    """The list of daemon task definition summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListDaemonTaskDefinitions request. When the results of a
    ListDaemonTaskDefinitions request exceed maxResults, this value can be used to retrieve the next page of results."""


class ListDaemonTaskDefinitionsResponseDict(TypedDict):
    daemon_task_definitions: NotRequired[list[DaemonTaskDefinitionSummaryDict]]
    next_token: NotRequired[str]
