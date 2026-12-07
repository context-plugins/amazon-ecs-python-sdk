from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeServiceDeploymentsRequest(SdkBaseModel):
    service_deployment_arns: list[str] = Field(alias="serviceDeploymentArns")
    """The ARN of the service deployment. You can specify a maximum of 20 ARNs."""


class DescribeServiceDeploymentsRequestDict(TypedDict):
    service_deployment_arns: list[str]
