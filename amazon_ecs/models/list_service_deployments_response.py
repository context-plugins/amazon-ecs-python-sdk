from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_deployment_brief import ServiceDeploymentBrief, ServiceDeploymentBriefDict


class ListServiceDeploymentsResponse(SdkBaseModel):
    service_deployments: Optional[list[ServiceDeploymentBrief]] = Field(default=UNSET, alias="serviceDeployments")
    """An overview of the service deployment, including the following properties: The ARN of the service deployment. The
    ARN of the service being deployed. The ARN of the cluster that hosts the service in the service deployment. The time
    that the service deployment started. The time that the service deployment completed. The service deployment status.
    Information about why the service deployment is in the current state. The ARN of the service revision that is being
    deployed."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The nextToken value to include in a future ListServiceDeployments request. When the results of a
    ListServiceDeployments request exceed maxResults, this value can be used to retrieve the next page of results. This
    value is null when there are no more results to return."""


class ListServiceDeploymentsResponseDict(TypedDict):
    service_deployments: NotRequired[list[ServiceDeploymentBriefDict]]
    next_token: NotRequired[str]
