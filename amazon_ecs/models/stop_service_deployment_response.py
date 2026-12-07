from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StopServiceDeploymentResponse(SdkBaseModel):
    service_deployment_arn: Optional[str] = Field(default=UNSET, alias="serviceDeploymentArn")
    """The ARN of the stopped service deployment."""


class StopServiceDeploymentResponseDict(TypedDict):
    service_deployment_arn: NotRequired[str]
