from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stop_type import StopTypeOrStr


class StopServiceDeploymentRequest(SdkBaseModel):
    service_deployment_arn: str = Field(alias="serviceDeploymentArn")
    """The ARN of the service deployment that you want to stop."""

    stop_type: Optional[StopTypeOrStr] = Field(default=UNSET, alias="stopType")
    """How you want Amazon ECS to stop the service. The valid values are ROLLBACK."""


class StopServiceDeploymentRequestDict(TypedDict):
    service_deployment_arn: str
    stop_type: NotRequired[StopTypeOrStr]
