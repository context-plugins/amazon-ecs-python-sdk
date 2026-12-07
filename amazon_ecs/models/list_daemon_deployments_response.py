from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daemon_deployment_summary import DaemonDeploymentSummary, DaemonDeploymentSummaryDict


class ListDaemonDeploymentsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListDaemonDeployments request. When the results of a
    ListDaemonDeployments request exceed maxResults, this value can be used to retrieve the next page of results."""

    daemon_deployments: Optional[list[DaemonDeploymentSummary]] = Field(default=UNSET, alias="daemonDeployments")
    """The list of daemon deployment summaries."""


class ListDaemonDeploymentsResponseDict(TypedDict):
    next_token: NotRequired[str]
    daemon_deployments: NotRequired[list[DaemonDeploymentSummaryDict]]
