from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daemon_summary import DaemonSummary, DaemonSummaryDict


class ListDaemonsResponse(SdkBaseModel):
    daemon_summaries_list: Optional[list[DaemonSummary]] = Field(default=UNSET, alias="daemonSummariesList")
    """The list of daemon summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListDaemons request. When the results of a ListDaemons request exceed
    maxResults, this value can be used to retrieve the next page of results."""


class ListDaemonsResponseDict(TypedDict):
    daemon_summaries_list: NotRequired[list[DaemonSummaryDict]]
    next_token: NotRequired[str]
