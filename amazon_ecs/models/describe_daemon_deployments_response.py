from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .daemon_deployment import DaemonDeployment, DaemonDeploymentDict
from .failure_model import FailureModel, FailureModelDict


class DescribeDaemonDeploymentsResponse(SdkBaseModel):
    failures: Optional[list[FailureModel]] = UNSET
    """Any failures associated with the call."""

    daemon_deployments: Optional[list[DaemonDeployment]] = Field(default=UNSET, alias="daemonDeployments")
    """The list of daemon deployments."""


class DescribeDaemonDeploymentsResponseDict(TypedDict):
    failures: NotRequired[list[FailureModelDict]]
    daemon_deployments: NotRequired[list[DaemonDeploymentDict]]
