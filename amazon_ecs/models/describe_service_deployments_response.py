from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failure_model import FailureModel, FailureModelDict
from .service_deployment import ServiceDeployment, ServiceDeploymentDict


class DescribeServiceDeploymentsResponse(SdkBaseModel):
    service_deployments: Optional[list[ServiceDeployment]] = Field(default=UNSET, alias="serviceDeployments")
    """The list of service deployments described."""

    failures: Optional[list[FailureModel]] = UNSET
    """Any failures associated with the call. If you decsribe a deployment with a service revision created before
    October 25, 2024, the call fails. The failure includes the service revision ARN and the reason set to MISSING."""


class DescribeServiceDeploymentsResponseDict(TypedDict):
    service_deployments: NotRequired[list[ServiceDeploymentDict]]
    failures: NotRequired[list[FailureModelDict]]
