from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeDaemonDeploymentsRequest(SdkBaseModel):
    daemon_deployment_arns: list[str] = Field(alias="daemonDeploymentArns")
    """The ARN of the daemon deployments to describe. You can specify up to 20 ARNs."""


class DescribeDaemonDeploymentsRequestDict(TypedDict):
    daemon_deployment_arns: list[str]
